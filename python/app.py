import os
import sys
import psycopg2 as pg
from psycopg2 import sql
from seed import seed

# -----------------------------
# Terminal single-key input
# -----------------------------
def get_single_key():
    """
    Read a single keypress from stdin without requiring Enter.
    Aids table navigation.
    """
    if os.name == "nt":
        import msvcrt
        ch = msvcrt.getch()
        # msvcrt returns bytes; decode if possible
        try:
            return ch.decode("utf-8")
        except Exception:
            return chr(ch[0])
    else:
        import tty
        import termios
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            ch = sys.stdin.read(1)
            return ch
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)


# -----------------------------
# Table visualization helpers
# -----------------------------
def format_table_page(col_names, rows):
    """Return a list of strings representing the table (header + rows)."""
    header = "| " + " | ".join(col_names) + " |"
    sep = "| " + " | ".join("-" * len(name) for name in col_names) + " |"
    lines = [header, sep]
    for row in rows:
        lines.append("| " + " | ".join(str(cell) for cell in row) + " |")
    return lines


def clear_screen():
    """
    Clear the terminal screen using ANSI escape codes.
    Used to keep terminal from showing whole history (makes it look more ui-ish)
    """
    sys.stdout.write("\x1b[2J\x1b[H")
    sys.stdout.flush()


def erase_last_input_char():
    """
    Use backspace and delete characters to remove the last typed char from terminal.
    Used for table navigation
    """
    # Backspace, overwrite with space, then backspace again
    sys.stdout.write("\b \b")
    # Also send DEL (0x7f) just in case terminal interprets it
    sys.stdout.write("\x7f")
    sys.stdout.flush()


# -----------------------------
# Pager: show 20 rows at a time -- visual pagination
# -----------------------------
def interactive_pager(col_names, rows, page_size=20):
    """
    Show rows in pages of page_size. Controls:
      n -> next page
      b -> previous page
      x -> exit pager (return to menu)
    """
    total = len(rows)
    if total == 0:
        print("No rows to display.")
        input("Press Enter to return to menu...")
        return

    page = 0
    last_command = None

    while True:
        start = page * page_size
        end = min(start + page_size, total)
        page_rows = rows[start:end]

        clear_screen()
        print(f"Showing rows {start + 1} - {end} of {total} (page {page + 1} of {((total - 1) // page_size) + 1})")
        print()
        for line in format_table_page(col_names, page_rows):
            print(line)
        print()
        print("Controls: [n] next  [b] back  [x] exit to menu")
        print("Press a key:" , end=" ", flush=True)

        key = get_single_key()
        # remove the pressed key from the prompt visually
        erase_last_input_char()

        last_command = key.lower()

        if last_command == "n":
            if end >= total:
                # already at last page
                print("\nAlready at last page. Press any key to continue...", end="", flush=True)
                get_single_key()
                erase_last_input_char()
            else:
                page += 1
        elif last_command == "b":
            if page == 0:
                print("\nAlready at first page. Press any key to continue...", end="", flush=True)
                get_single_key()
                erase_last_input_char()
            else:
                page -= 1
        elif last_command == "x":
            # clear screen once before returning to menu
            clear_screen()
            return
        else:
            # ignore other keys
            print("\nUnrecognized key. Use n, b, or x. Press any key to continue...", end="", flush=True)
            get_single_key()
            erase_last_input_char()


# -----------------------------
# Print table from cursor (non-paged)
# -----------------------------
def print_table_from_cursor(cursor):
    col_names = [desc[0] for desc in cursor.description]
    rows = cursor.fetchall()
    interactive_pager(col_names, rows)


# -----------------------------
# Query dispatcher
# -----------------------------
def summarize(cursor, option):
    # Implements queries documented in queries.sql
    try:
        match option:

            # 1. Cards per set
            case "set":
                query = sql.SQL("""
                    SELECT
                        s.englishName,
                        s.language,
                        COUNT(*) AS cards
                    FROM
                        printed p
                        JOIN set_released s ON s.set_id = p.set_id
                    GROUP BY
                        s.set_id;
                """)

            # 2. Cards per Pokémon
            case "pokemon":
                query = sql.SQL("""
                    SELECT
                        d.englishName,
                        COUNT(*) AS count
                    FROM
                        printed p
                        JOIN pokedex d ON p.dexNo = d.dexNo
                    GROUP BY
                        d.englishName;
                """)

            # 3. Cards per artist
            case "artist":
                query = sql.SQL("""
                    SELECT
                        a.name,
                        COUNT(*) AS count
                    FROM
                        artist a
                        JOIN printed p ON p.artist = a.name
                    GROUP BY
                        a.name;
                """)

            # 4. Evolution chains
            case "evolutions":
                query = sql.SQL("""
                    SELECT
                        p0.englishName AS basic,
                        p1.englishName AS stage1,
                        p2.englishName AS stage2
                    FROM
                        evolutions b
                        LEFT JOIN pokedex p0 ON b.evolvesFrom = p0.id
                        LEFT JOIN pokedex p1 ON b.evolvesTo = p1.id
                        LEFT JOIN evolutions s1 ON b.evolvesTo = s1.evolvesFrom
                        LEFT JOIN pokedex p2 ON s1.evolvesTo = p2.id
                    WHERE
                        NOT EXISTS (
                            SELECT 1
                            FROM evolutions s2
                            WHERE s2.evolvesTo = b.evolvesFrom
                        );
                """)

            # 5. Cards for a specific Pokémon (case-insensitive)
            case "cards":
                name = input("Enter Pokémon name: ").strip()
                query = sql.SQL("""
                    SELECT
                        d.englishName,
                        CONCAT(p.cardNumber, '/', s.numberOfCards) AS cardNumber,
                        CONCAT(s.language, ' ', s.englishName) AS set,
                        p.priceChartLink,
                        p.rarity,
                        p.holographics,
                        p.artist
                    FROM
                        printed p
                        JOIN pokedex d ON p.dexNo = d.dexNo
                        JOIN set_released s ON s.set_id = p.set_id
                    WHERE
                        d.englishName ILIKE %s
                    ORDER BY
                        d.englishName, s.englishName, p.cardNumber;
                """)
                cursor.execute(query, (name,))
                print_table_from_cursor(cursor)
                return

            case _:
                print("Invalid option.")
                return

        cursor.execute(query)
        print_table_from_cursor(cursor)

    except Exception as e:
        print(f"Error in querying data: {e}")
        input("Press Enter to return to menu...")


# -----------------------------
# View relations (tables) and SELECT * on them
# -----------------------------
def list_tables(cursor):
    try:
        cursor.execute(
            """
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
              AND table_type = 'BASE TABLE'
            ORDER BY table_name;
            """
        )
        tables = [row[0] for row in cursor.fetchall()]
        return tables
    except Exception as e:
        print(f"Error listing tables: {e}")
        return []


def view_relation(cursor):
    tables = list_tables(cursor)
    if not tables:
        print("No tables found.")
        input("Press Enter to return to menu...")
        return

    while True:
        clear_screen()
        print("\nAvailable tables:")
        for i, t in enumerate(tables, start=1):
            print(f"{i}. {t}")
        print("0. Cancel")
        choice = input("Select a table number to view (SELECT *): ").strip()
        if not choice.isdigit():
            print("Invalid selection.")
            input("Press Enter to continue...")
            continue

        idx = int(choice)
        if idx == 0:
            return
        if idx < 1 or idx > len(tables):
            print("Invalid selection.")
            input("Press Enter to continue...")
            continue

        table_name = tables[idx - 1]
        try:
            query = sql.SQL("SELECT * FROM {};").format(sql.Identifier(table_name))
            cursor.execute(query)
            col_names = [desc[0] for desc in cursor.description]
            rows = cursor.fetchall()
            interactive_pager(col_names, rows)
            return
        except Exception as e:
            print(f"Error querying table {table_name}: {e}")
            input("Press Enter to continue...")
            return


# -----------------------------
# CLI Menu
# -----------------------------
def menu():
    clear_screen()
    print("=== Pokémon DB Summary Menu ===")
    print("1. Cards per set")
    print("2. Cards per Pokémon")
    print("3. Cards per artist")
    print("4. Evolution chains")
    print("5. Cards for a specific Pokémon")
    print("6. View relations (SELECT * from a table)")
    print("0. Exit")
    return input("Choose an option: ").strip()


# -----------------------------
# Function Shell (Called by run.sh)
# -----------------------------
def app():
    conn_str = "dbname=pokedb user=postgres password=password host=localhost port=5432"
    conn = pg.connect(conn_str)
    conn.autocommit = True
    cur = conn.cursor()

    try:
        while True:
            choice = menu()

            match choice:
                case "1":
                    summarize(cur, "set")
                case "2":
                    summarize(cur, "pokemon")
                case "3":
                    summarize(cur, "artist")
                case "4":
                    summarize(cur, "evolutions")
                case "5":
                    summarize(cur, "cards")
                case "6":
                    view_relation(cur)
                case "0":
                    print("Goodbye.")
                    break
                case _:
                    print("Invalid selection.")
                    input("Press Enter to continue...")
    finally:
        cur.close()
        conn.close()

app()

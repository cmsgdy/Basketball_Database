import mysql.connector

def compare_players(player1_id, player2_id):
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="beastmodE8*",
            database="LEAGUE"
        )
        cursor = conn.cursor()

        # SQL to fetch stats and name
        query = """
        SELECT P.name, S.avg_points, S.avg_rebounds, S.avg_assist
        FROM Player P
        JOIN Player_Stats S ON P.player_id = S.player_id
        WHERE P.player_id = %s
        """

        # Player 1
        cursor.execute(query, (player1_id,))
        p1 = cursor.fetchone()
        if not p1:
            print(f"Player ID {player1_id} not found.")
            return
        cursor.execute(query, (player2_id,))
        p2 = cursor.fetchone()
        if not p2:
            print(f"Player ID {player2_id} not found.")
            return
        print("\nPlayer Comparison:")
        print(f"{'Stat':<15}{p1[0]:<20}{p2[0]:<20}")
        print("-" * 55)
        print(f"{'Avg Points':<15}{p1[1]:<20}{p2[1]:<20}")
        print(f"{'Avg Rebounds':<15}{p1[2]:<20}{p2[2]:<20}")
        print(f"{'Avg Assists':<15}{p1[3]:<20}{p2[3]:<20}")

    except mysql.connector.Error as err:
        print(f"Database error: {err}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()

import mysql.connector

def trade_player_to_team(player_id, new_team_id):
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="beastmodE8*",
            database="LEAGUE"
        )
        cursor = conn.cursor()

        # Check if player exists
        cursor.execute("SELECT name, team_id FROM Player WHERE player_id = %s", (player_id,))
        player = cursor.fetchone()
        if not player:
            print(f"Player ID {player_id} not found.")
            return

        old_team_id = player[1]
        player_name = player[0]

        # Check if new team exists
        cursor.execute("SELECT team_id FROM Team WHERE team_id = %s", (new_team_id,))
        if not cursor.fetchone():
            print(f"Team ID {new_team_id} not found.")
            return

        # Update player's team
        cursor.execute("""
            UPDATE Player
            SET team_id = %s
            WHERE player_id = %s
        """, (new_team_id, player_id))
        conn.commit()

        print(f"{player_name} (Player ID {player_id}) has been traded from Team {old_team_id} to Team {new_team_id}.")

    except mysql.connector.Error as err:
        print(f"Database error: {err}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()



def trade_player_to_team(player_id, new_team_id):
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="beastmodE8*",
            database="LEAGUE"
        )
        cursor = conn.cursor()

        # Check if player exists
        cursor.execute("SELECT name, team_id FROM Player WHERE player_id = %s", (player_id,))
        player = cursor.fetchone()
        if not player:
            print(f"Player ID {player_id} not found.")
            return

        old_team_id = player[1]
        player_name = player[0]

        # Check if new team exists
        cursor.execute("SELECT team_id FROM Team WHERE team_id = %s", (new_team_id,))
        if not cursor.fetchone():
            print(f"Team ID {new_team_id} not found.")
            return

        # Update player's team
        cursor.execute("""
            UPDATE Player
            SET team_id = %s
            WHERE player_id = %s
        """, (new_team_id, player_id))
        conn.commit()

        print(f"{player_name} (Player ID {player_id}) has been traded from Team {old_team_id} to Team {new_team_id}.")

    except mysql.connector.Error as err:
        print(f"Database error: {err}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
import mysql.connector

def get_top_scorer_by_team(team_id):
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="beastmodE8*",
            database="LEAGUE"
        )
        cursor = conn.cursor()

        # Query: Join Player and Player_Stats to find highest avg_points on the team
        query = """
        SELECT P.name, S.avg_points
        FROM Player P
        JOIN Player_Stats S ON P.player_id = S.player_id
        WHERE P.team_id = %s
        ORDER BY S.avg_points DESC
        LIMIT 1
        """

        cursor.execute(query, (team_id,))
        result = cursor.fetchone()

        if result:
            print(f"Top scorer for Team {team_id}: {result[0]} with {result[1]} avg points.")
        else:
            print(f"No players or stats found for Team ID {team_id}.")

    except mysql.connector.Error as err:
        print(f"Database error: {err}")
    finally:
        if 'conn' in locals() and conn.is_connected():
            cursor.close()
            conn.close()



compare_players(1001, 1003)
trade_player_to_team(1003, 102)
get_top_scorer_by_team(103)



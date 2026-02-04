



#!/usr/bin/env python3

import rclpy
import random
import time

# -------------------------------
# Robot setup
# -------------------------------
ROBOT_ID = "dsr01"
ROBOT_MODEL = "a0509"

import DR_init
DR_init.__dsr__id = ROBOT_ID
DR_init.__dsr__model = ROBOT_MODEL


# -------------------------------
# Tic Tac Toe Logic
# -------------------------------
class TicTacToe:
    def __init__(self):
        self.board = [[" "]*3 for _ in range(3)]

    def print_board(self):
        print("\nCurrent Board:")
        for i in range(3):
            print(" " + " | ".join(self.board[i]))
            if i < 2:
                print("---+---+---")

    def user_move(self):
        while True:
            try:
                r, c = map(int, input("Your move (row col 1-3): ").split())
                r -= 1
                c -= 1
                if 0 <= r <= 2 and 0 <= c <= 2 and self.board[r][c] == " ":
                    self.board[r][c] = "O"
                    return r, c
                else:
                    print("❌ Invalid move")
            except:
                print("⚠️ Enter like: 1 2")

    def robot_move(self):
        empty = [(i, j) for i in range(3) for j in range(3)
                 if self.board[i][j] == " "]
        r, c = random.choice(empty)
        self.board[r][c] = "X"
        return r, c


# -------------------------------
# DRAW X
# -------------------------------
def draw_cross(movel, pos):
    x, y, z, rx, ry, rz = pos
    LIFT = 80
    STROKE = 45

    approach = [x, y, z + LIFT, rx, ry, rz]

    p1 = [x - STROKE, y - STROKE, z, rx, ry, rz]
    p2 = [x + STROKE, y + STROKE, z, rx, ry, rz]

    p3 = [x - STROKE, y + STROKE, z, rx, ry, rz]
    p4 = [x + STROKE, y - STROKE, z, rx, ry, rz]

    movel(approach, v=120, a=200)
    movel(p1, v=80, a=150)
    movel(p2, v=80, a=150)
    movel(approach, v=120, a=200)

    movel(p3, v=80, a=150)
    movel(p4, v=80, a=150)
    movel(approach, v=120, a=200)


# -------------------------------
# POINT USER CELL (NO TOUCH)
# -------------------------------
def point_cell(movel, pos):
    x, y, z, rx, ry, rz = pos
    movel([x, y, z + 90, rx, ry, rz], v=120, a=200)
    time.sleep(1)


# -------------------------------
# MAIN
# -------------------------------
def main():
    rclpy.init()
    node = rclpy.create_node("dsr_tictactoe", namespace=ROBOT_ID)
    DR_init.__dsr__node = node

    from DSR_ROBOT2 import movej, movel, set_velx, set_accx

    set_velx(200, 200)
    set_accx(300, 300)

    JReady = [0, -10, 90, 0, 60, 0]
    movej(JReady, v=60, a=60)

    grid = [
        [[260, -110, 195, 180, 0, 180],
         [260,    0, 195, 180, 0, 180],
         [260,  110, 195, 180, 0, 180]],
        [[430, -110, 195, 180, 0, 180],
         [430,    0, 195, 180, 0, 180],
         [430,  110, 195, 180, 0, 180]],
        [[580, -110, 195, 180, 0, 180],
         [580,    0, 195, 180, 0, 180],
         [580,  110, 195, 180, 0, 180]]
    ]

    game = TicTacToe()

    try:
        while True:
            game.print_board()

            # User turn
            ur, uc = game.user_move()
            point_cell(movel, grid[ur][uc])
            movej(JReady, v=60, a=60)

            # Robot turn
            rr, rc = game.robot_move()
            draw_cross(movel, grid[rr][rc])
            movej(JReady, v=60, a=60)

    except KeyboardInterrupt:
        print("\nGame stopped")

    finally:
        movej(JReady, v=40, a=40)
        rclpy.shutdown()


if __name__ == "__main__":
    main()

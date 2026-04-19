import tkinter as tk
from tkinter import font

# ─── Palette ────────────────────────────────────────────────────────────────
BG        = "#0d0d0d"
PANEL     = "#141414"
BORDER    = "#1e1e1e"
X_COLOR   = "#ff4d6d"
O_COLOR   = "#00d4ff"
TIE_COLOR = "#aaaaaa"
TEXT_LITE = "#f0f0f0"
TEXT_DIM  = "#555555"
ACCENT    = "#222222"

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
    (0, 4, 8), (2, 4, 6),             # diagonals
]

class TicTacToe:
    def __init__(self,root):
        self.root = root
        self.root.title("Tic ⩆ Tac ⩆ Toe")
        self.root.resizable(False,False)
        self.root.configure(bg=BG)

        #Font
        self.title_font = tk.font.Font(family="Courier New", size=18, weight="bold")
        self.score_font = tk.font.Font(family="Courier New", size=13)
        self.status_font = tk.font.Font(family="Courier New", size=11, weight="bold")
        self.button_font = tk.font.Font(family="Courier Name", size=10)

        self.board = [""]*9
        self.current = "X"
        self.score = {'X':0, 'O':0, 'Ties':0}
        self.game_over = False
        self.cell_widgets = []

        self._build_ui()

    def _build_ui(self):
        #Title bar
        title_frame = tk.Frame(self.root, bg=BG, pady=18)
        title_frame.pack(fill="x")
        tk.Label(
            title_frame, text="Tic ⩆ Tac ⩆ Toe",
            font=self.title_font, bg=BG, fg=TEXT_LITE
        ).pack()

        #Score part
        score_frame = tk.Frame(self.root, bg=BG, pady=10, padx=20)
        score_frame.pack(fill="x", padx=30)

        self.lbl_x_score = self._score_block(score_frame,"X", X_COLOR, side="left")
        self.lbl_tie_score = self._score_block(score_frame,"-", TIE_COLOR, side="left")
        self.lbl_o_score = self._score_block(score_frame,"O", O_COLOR, side="right")

        #Status Label
        status_frame = tk.Frame(self.root, bg=BG, pady=14)
        status_frame.pack(fill="x")
        self.status_var = tk.StringVar(value="X's turn")
        self.status_lbl = tk.Label(
            status_frame, textvariable=self.status_var,
            font=self.status_font, bg=BG, fg=X_COLOR
        )
        self.status_lbl.pack()

        #Board
        board_outer = tk.Frame(self.root, bg=BG, padx=30, pady=4)
        board_outer.pack()
        board_frame = tk.Frame(board_outer, bg=BORDER, padx=2, pady=2)
        board_frame.pack()

        for i in range(9):
            row, col = divmod(i,3)
            cell = tk.Canvas(
                board_frame,
                width=120, height=120,
                bg=PANEL, highlightthickness=1,
                highlightbackground=BORDER, cursor="hand2"
            )
            cell.grid(row=row, column=col, padx=2, pady=2)
            cell.bind("<Button-1>", lambda e, idx=i: self._on_click(idx))
            cell.bind("<Enter>", lambda e, c=cell, idx=i: self._hover(c,idx,True))
            cell.bind("<Leave>", lambda e, c=cell, idx=i: self._hover(c,idx,False))
            self.cell_widgets.append(cell)

        #Reset button
        btn_frame = tk.Frame(self.root, bg=BG, pady=18)
        btn_frame.pack()
        self.rst_btn = tk.Button(
            btn_frame, text="[ NEW GAME ]",
            font=self.button_font, bg=BG, fg=TEXT_DIM,
            activebackground=BG, activeforeground=TEXT_LITE,
            relief="flat", borderwidth=0, cursor="hand2",
            command=self._reset_game
        )
        self.rst_btn.pack()
        self.rst_btn.bind("<Enter>", lambda e: self.rst_btn.config(fg=TEXT_LITE))
        self.rst_btn.bind("<Leave>", lambda e: self.rst_btn.config(fg=TEXT_DIM))

    def _score_block(self, parent, symbol, color, side):
        f = tk.Frame(parent, bg=PANEL, padx=16)
        f.pack(side=side, expand=True)
        tk.Label(f, text=symbol, font=self.score_font, bg=PANEL, fg=color).pack()
        lbl = tk.Label(f, text="O", font=self.score_font, bg=PANEL, fg=TEXT_DIM)
        lbl.pack()
        return lbl
    
    ##---GAME LOGIC---##
    def _on_click(self,idx):
        if self.game_over or self.board[idx]:
            return
        self.board[idx] = self.current
        self._draw_symbol(idx, self.current)

        winner = self._check_winner()
        if winner:
            self.game_over = True
            if winner == "Tie":
                self.score["Ties"]+=1
                self._set_status("It's a tie", TIE_COLOR)
                self._update_scores()
            else:
                self.score[winner]+=1
                color = X_COLOR if winner == "X" else O_COLOR
                self._set_status(f"{winner} wins!", X_COLOR)
                self._update_scores()
                self._flash_winner(winner)
        else:
            self.current = "O" if self.current == "X" else "X"
            color = O_COLOR if self.current == "O" else X_COLOR
            self._set_status(f"{self.current}'s turn", X_COLOR)
        
    def _check_winner(self):
        b = self.board
        for a,c,d in WIN_LINES:
            if b[a] and b[a] == b[c] == b[d]:
                return b[a]
        if all(b):
            return "Tie"
        return None
    
    def _reset_game(self):
        self.board = [""]*9
        self.current = "X"
        self.game_over=False
        for cell in self.cell_widgets:
            cell.delete("all")
            cell.config(bg=PANEL, highlightbackground=BORDER,highlightthickness=1)
        self._set_status("X's turn", X_COLOR)

    ## Drawing ##
    def _draw_symbol(self, idx, player):
        cell = self.cell_widgets[idx]
        w , h = 120, 120
        pad =22
        if player == "X":
            cell.create_line(pad,pad, w-pad, h-pad, fill=X_COLOR, width=5, capstyle="round")
            cell.create_line(w-pad, pad, pad, h-pad, fill=X_COLOR, width=5, capstyle="round")
        else:
            cell.create_oval(pad,pad,h-pad,w-pad, outline=O_COLOR, width=5)
        
    def _hover(self,cell,idx,entering):
        if self.game_over or self.board[idx]:
            return
        color = "#1a1a1a" if entering else PANEL
        cell.config(bg=color)
        
    def _update_scores(self):
        self.lbl_x_score.config(text=str(self.score["X"]))
        self.lbl_o_score.config(text=str(self.score["O"]))
        self.lbl_tie_score.config(text=str(self.score["Ties"]))

    def _set_status(self,text,color):
        self.status_var.set(text)
        self.status_lbl.config(fg=color)

    def _flash_winner(self, winner):
        color = X_COLOR if winner == "X" else O_COLOR
        b = self.board
        win_indices= []
        for a,c,d in WIN_LINES:
            if b[a] == b[c] == b[d] == winner:
                win_indices = [a,c,d]
                break

        steps=6
        bright= "#ffffff"

        def pulse(step=0):
            if step >= steps*2:
                for i in win_indices:
                    self.cell_widgets[i].config(highlightthickness=2, highlightbackground=color)
                return
            highlight = bright if step % 2== 0 else color
            for i in win_indices:
                self.cell_widgets[i].config(highlightbackground=highlight, highlightthickness=2)
            self.root.after(160, lambda:pulse(step+1))

        pulse()

#----Entry Point---#
if __name__ == "__main__":
    root = tk.Tk()
    root.configure(bg="#0d0d0d")
    #Center the window
    root.update_idletasks()
    w,h = 440, 650
    x = (root.winfo_screenwidth() -w) // 2
    y = (root.winfo_screenheight() -h) // 2
    root.geometry(f"{w}x{h}+{x}+{y}")
    app = TicTacToe(root)
    root.mainloop()

import tkinter as tk
from tkinter import messagebox

# ---------------------- Estilo / Paleta ----------------------
PALETTA = {
    "bg_app":      "#f5f7fb",
    "bg_cards":    "#e9eef5",
    "bg_board":    "#dfe7f1",
    "btn_bg":      "#ffffff",
    "btn_fg":      "#1f2937",
    "primary":     "#2b6cb0",
    "primary_fg":  "#ffffff",
    "accent":      "#3182ce",
    "win":         "#c6f6d5",
    "divider":     "#cbd5e1",
    "score_fg":    "#0f172a",
}

# ---------------------- Lógica / Estado ----------------------
current_player = "X"
scores = {"X": 0, "O": 0}
board = [["" for _ in range(3)] for _ in range(3)]
buttons = [[None for _ in range(3)] for _ in range(3)]
game_over = False

def set_status(texto):
    status_label.config(text=texto)

def atualizar_placar():
    lbl_score_x.config(text=f"Pontos X: {scores['X']}")
    lbl_score_o.config(text=f"Pontos O: {scores['O']}")

def alternar_jogador():
    global current_player
    current_player = "O" if current_player == "X" else "X"
    set_status(f"Vez de: {current_player}")

def checar_vencedor():
    # Retorna (vencedor, lista_de_casas_vencedoras) ou (None, [])
    linhas = [ [(0,0),(0,1),(0,2)],
               [(1,0),(1,1),(1,2)],
               [(2,0),(2,1),(2,2)] ]
    colunas = [ [(0,0),(1,0),(2,0)],
                [(0,1),(1,1),(2,1)],
                [(0,2),(1,2),(2,2)] ]
    diags = [ [(0,0),(1,1),(2,2)],
              [(0,2),(1,1),(2,0)] ]
    for trio in (linhas + colunas + diags):
        valores = [board[r][c] for r,c in trio]
        if valores[0] != "" and valores.count(valores[0]) == 3:
            return valores[0], trio
    return None, []

def tabuleiro_cheio():
    return all(board[r][c] != "" for r in range(3) for c in range(3))

def destacar_vitoria(casas):
    for r, c in casas:
        buttons[r][c].config(background=PALETTA["win"])

def desabilitar_tabuleiro():
    for r in range(3):
        for c in range(3):
            buttons[r][c]["state"] = "disabled"

def habilitar_tabuleiro():
    for r in range(3):
        for c in range(3):
            buttons[r][c]["state"] = "normal"

def clicar(r, c):
    global game_over
    if game_over or board[r][c] != "":
        return
    board[r][c] = current_player
    buttons[r][c].config(text=current_player, foreground=PALETTA["btn_fg"])

    vencedor, casas = checar_vencedor()
    if vencedor:
        game_over = True
        scores[vencedor] += 1
        atualizar_placar()
        destacar_vitoria(casas)
        set_status(f"{vencedor} venceu! Clique em Reiniciar para nova partida.")
        desabilitar_tabuleiro()
        return

    if tabuleiro_cheio():
        game_over = True
        set_status("Empate! Clique em Reiniciar para nova partida.")
        desabilitar_tabuleiro()
        return

    alternar_jogador()

def reiniciar_partida():
    """Limpa o tabuleiro e mantém o placar."""
    global board, current_player, game_over
    board = [["" for _ in range(3)] for _ in range(3)]
    for r in range(3):
        for c in range(3):
            buttons[r][c].config(text="", background=PALETTA["btn_bg"])
    current_player = "X"
    game_over = False
    habilitar_tabuleiro()
    set_status("Nova partida! Vez de: X")

def zerar_placar():
    scores["X"] = 0
    scores["O"] = 0
    atualizar_placar()
    set_status("Placar zerado.")

def mostrar_creditos():
    messagebox.showinfo(
        "Créditos",
        "Jogo da Velha (Tkinter)\nAutores: Seu Nome & Equipe\nTurma: XYZ\nProfessor(a): ...\n2025"
    )

# ---------------------- UI / Layout (grid) ----------------------
root = tk.Tk()
root.title("Ex58 – Jogo da Velha (Tkinter)")  # Pode renomear ao salvar
root.configure(bg=PALETTA["bg_app"])
root.minsize(520, 640)

# Tornar a coluna 0 expansível para centralizar os frames
root.grid_columnconfigure(0, weight=1)

# Linha 0: Placar
frame_placar = tk.Frame(root, bg=PALETTA["bg_cards"], bd=1, relief="solid", highlightthickness=0)
frame_placar.grid(row=0, column=0, sticky="ew", padx=20, pady=(20, 10))
frame_placar.grid_columnconfigure(0, weight=1)
frame_placar.grid_columnconfigure(1, weight=1)

lbl_titulo = tk.Label(
    frame_placar, text="Placar", font=("Helvetica", 14, "bold"),
    bg=PALETTA["bg_cards"], fg=PALETTA["score_fg"]
)
lbl_titulo.grid(row=0, column=0, columnspan=2, pady=(10, 6))

lbl_score_x = tk.Label(
    frame_placar, text="Pontos X: 0",
    font=("Helvetica", 14), bg=PALETTA["bg_cards"], fg=PALETTA["score_fg"]
)
lbl_score_x.grid(row=1, column=0, pady=(0, 12))

lbl_score_o = tk.Label(
    frame_placar, text="Pontos O: 0",
    font=("Helvetica", 14), bg=PALETTA["bg_cards"], fg=PALETTA["score_fg"]
)
lbl_score_o.grid(row=1, column=1, pady=(0, 12))

# Linha 1: Tabuleiro (3x3)
frame_board = tk.Frame(root, bg=PALETTA["bg_board"], bd=1, relief="solid")
frame_board.grid(row=1, column=0, padx=20, pady=10)
for i in range(3):
    frame_board.grid_columnconfigure(i, weight=1)

# Criar botões do tabuleiro
for r in range(3):
    for c in range(3):
        btn = tk.Button(
            frame_board,
            text="",
            font=("Helvetica", 32),
            width=5, height=2,
            bg=PALETTA["btn_bg"], fg=PALETTA["btn_fg"],
            activebackground=PALETTA["accent"], activeforeground=PALETTA["primary_fg"],
            bd=0, highlightthickness=0,
            command=lambda rr=r, cc=c: clicar(rr, cc)
        )
        btn.grid(row=r, column=c, padx=6, pady=6)
        buttons[r][c] = btn

# Linha 2: Controles
frame_controles = tk.Frame(root, bg=PALETTA["bg_app"])
frame_controles.grid(row=2, column=0, pady=(10, 6))

btn_reiniciar = tk.Button(
    frame_controles, text="Reiniciar Partida",
    font=("Helvetica", 11, "bold"),
    bg=PALETTA["primary"], fg=PALETTA["primary_fg"],
    activebackground=PALETTA["accent"], activeforeground=PALETTA["primary_fg"],
    bd=0, padx=14, pady=8, cursor="hand2",
    command=reiniciar_partida
)
btn_reiniciar.grid(row=0, column=0, padx=8, pady=8)

btn_zerar = tk.Button(
    frame_controles, text="Zerar Placar",
    font=("Helvetica", 11, "bold"),
    bg=PALETTA["primary"], fg=PALETTA["primary_fg"],
    activebackground=PALETTA["accent"], activeforeground=PALETTA["primary_fg"],
    bd=0, padx=14, pady=8, cursor="hand2",
    command=zerar_placar
)
btn_zerar.grid(row=0, column=1, padx=8, pady=8)

btn_creditos = tk.Button(
    frame_controles, text="Créditos",
    font=("Helvetica", 11, "bold"),
    bg=PALETTA["primary"], fg=PALETTA["primary_fg"],
    activebackground=PALETTA["accent"], activeforeground=PALETTA["primary_fg"],
    bd=0, padx=14, pady=8, cursor="hand2",
    command=mostrar_creditos
)
btn_creditos.grid(row=0, column=2, padx=8, pady=8)

# Linha 3 (opcional): Status
status_label = tk.Label(
    root, text="Nova partida! Vez de: X",
    font=("Helvetica", 11), bg=PALETTA["bg_app"], fg="#334155"
)
status_label.grid(row=3, column=0, pady=(6, 20))

# Estado inicial
set_status("Nova partida! Vez de: X")

# Execução
root.mainloop()
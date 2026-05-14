import customtkinter as ctk
from tkinter import filedialog, messagebox
from pathlib import Path


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Configuração principal da janela
        self.title("Gerador de Arquivo")
        self.geometry("820x480")
        self.minsize(720, 420)

        # Aparência inicial
        self.tema_atual = "dark"
        ctk.set_appearance_mode(self.tema_atual)
        ctk.set_default_color_theme("blue")

        # Variáveis
        self.origem_var = ctk.StringVar()
        self.destino_var = ctk.StringVar()
        self.status_var = ctk.StringVar(value="Aguardando seleção dos caminhos...")

        # Controle do menu lateral
        self.menu_aberto = False
        self.menu_frame = None
        self.content_frame = None

        self.criar_layout_base()
        self.carregar_tela_principal()

    def criar_layout_base(self):
        # Layout geral da janela
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Barra superior estreita
        self.top_bar = ctk.CTkFrame(self, height=42, corner_radius=0)
        self.top_bar.grid(row=0, column=0, sticky="ew")
        self.top_bar.grid_propagate(False)

        self.top_bar.grid_columnconfigure(1, weight=1)

        # Botão menu hambúrguer
        self.menu_button = ctk.CTkButton(
            self.top_bar,
            text="☰",
            width=44,
            height=30,
            font=ctk.CTkFont(size=22, weight="bold"),
            fg_color="transparent",
            hover_color=("gray80", "gray25"),
            command=self.alternar_menu
        )
        self.menu_button.grid(row=0, column=0, padx=(8, 4), pady=6, sticky="w")

        # Título na barra superior
        self.top_title = ctk.CTkLabel(
            self.top_bar,
            text="Gerador de Arquivo",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        self.top_title.grid(row=0, column=1, sticky="w")

        # Botão tema na direita
        self.tema_button = ctk.CTkButton(
            self.top_bar,
            text="☀️",
            width=38,
            height=30,
            font=ctk.CTkFont(size=16),
            command=self.alternar_tema
        )
        self.tema_button.grid(row=0, column=2, padx=(4, 10), pady=6, sticky="e")

        # Área central
        self.body_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.body_frame.grid(row=1, column=0, sticky="nsew")
        self.body_frame.grid_columnconfigure(1, weight=1)
        self.body_frame.grid_rowconfigure(0, weight=1)

        # Menu lateral, inicialmente recolhido
        self.menu_frame = ctk.CTkFrame(self.body_frame, width=0, corner_radius=0)
        self.menu_frame.grid(row=0, column=0, sticky="ns")
        self.menu_frame.grid_propagate(False)

        # Conteúdo principal
        self.content_frame = ctk.CTkFrame(self.body_frame, corner_radius=0, fg_color="transparent")
        self.content_frame.grid(row=0, column=1, sticky="nsew")
        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_rowconfigure(0, weight=1)

        # Barra inferior estreita
        self.bottom_bar = ctk.CTkFrame(self, height=30, corner_radius=0)
        self.bottom_bar.grid(row=2, column=0, sticky="ew")
        self.bottom_bar.grid_propagate(False)
        self.bottom_bar.grid_columnconfigure(0, weight=1)

        self.bottom_status = ctk.CTkLabel(
            self.bottom_bar,
            textvariable=self.status_var,
            font=ctk.CTkFont(size=12),
            text_color="gray70"
        )
        self.bottom_status.grid(row=0, column=0, padx=12, sticky="w")

    def alternar_menu(self):
        if self.menu_aberto:
            self.recolher_menu()
        else:
            self.abrir_menu()

    def abrir_menu(self):
        self.menu_aberto = True
        self.menu_frame.configure(width=210)

        # Limpa conteúdo anterior do menu
        for widget in self.menu_frame.winfo_children():
            widget.destroy()

        menu_titulo = ctk.CTkLabel(
            self.menu_frame,
            text="Menu",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        menu_titulo.pack(anchor="w", padx=18, pady=(20, 16))

        btn_principal = ctk.CTkButton(
            self.menu_frame,
            text="Tela Principal",
            height=38,
            anchor="w",
            command=self.carregar_tela_principal
        )
        btn_principal.pack(fill="x", padx=14, pady=6)

        btn_novo = ctk.CTkButton(
            self.menu_frame,
            text="Novo Arquivo",
            height=38,
            anchor="w",
            command=self.carregar_tela_principal
        )
        btn_novo.pack(fill="x", padx=14, pady=6)

        btn_config = ctk.CTkButton(
            self.menu_frame,
            text="Configurações",
            height=38,
            anchor="w",
            command=self.carregar_tela_configuracoes
        )
        btn_config.pack(fill="x", padx=14, pady=6)

        btn_sair = ctk.CTkButton(
            self.menu_frame,
            text="Sair",
            height=38,
            anchor="w",
            fg_color="#8B0000",
            hover_color="#A00000",
            command=self.destroy
        )
        btn_sair.pack(fill="x", padx=14, pady=(24, 6))

    def recolher_menu(self):
        self.menu_aberto = False
        self.menu_frame.configure(width=0)

        for widget in self.menu_frame.winfo_children():
            widget.destroy()

    def limpar_content_frame(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()

    def carregar_tela_principal(self):
        self.limpar_content_frame()
        self.status_var.set("Tela principal carregada.")

        # Container principal
        main_frame = ctk.CTkFrame(self.content_frame, corner_radius=18)
        main_frame.grid(row=0, column=0, padx=24, pady=24, sticky="nsew")

        main_frame.grid_columnconfigure(0, weight=1)

        # Cabeçalho
        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.grid(row=0, column=0, padx=24, pady=(24, 6), sticky="ew")
        header_frame.grid_columnconfigure(0, weight=1)

        titulo = ctk.CTkLabel(
            header_frame,
            text="Gerador de Arquivo",
            font=ctk.CTkFont(size=26, weight="bold")
        )
        titulo.grid(row=0, column=0, sticky="w")

        subtitulo = ctk.CTkLabel(
            main_frame,
            text="Selecione o arquivo de origem e a pasta de destino para gerar o novo arquivo.",
            font=ctk.CTkFont(size=14),
            text_color="gray70"
        )
        subtitulo.grid(row=1, column=0, padx=24, pady=(0, 24), sticky="w")

        # Card de origem
        origem_frame = ctk.CTkFrame(main_frame, corner_radius=14)
        origem_frame.grid(row=2, column=0, padx=24, pady=(0, 16), sticky="ew")
        origem_frame.grid_columnconfigure(0, weight=1)

        origem_label = ctk.CTkLabel(
            origem_frame,
            text="Arquivo de origem",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        origem_label.grid(row=0, column=0, padx=16, pady=(14, 6), sticky="w")

        origem_input_frame = ctk.CTkFrame(origem_frame, fg_color="transparent")
        origem_input_frame.grid(row=1, column=0, padx=16, pady=(0, 16), sticky="ew")
        origem_input_frame.grid_columnconfigure(0, weight=1)

        origem_entry = ctk.CTkEntry(
            origem_input_frame,
            textvariable=self.origem_var,
            height=38,
            placeholder_text="Selecione o arquivo de origem..."
        )
        origem_entry.grid(row=0, column=0, padx=(0, 10), sticky="ew")

        origem_button = ctk.CTkButton(
            origem_input_frame,
            text="Selecionar",
            width=120,
            height=38,
            command=self.selecionar_arquivo_origem
        )
        origem_button.grid(row=0, column=1)

        # Card de destino
        destino_frame = ctk.CTkFrame(main_frame, corner_radius=14)
        destino_frame.grid(row=3, column=0, padx=24, pady=(0, 16), sticky="ew")
        destino_frame.grid_columnconfigure(0, weight=1)

        destino_label = ctk.CTkLabel(
            destino_frame,
            text="Pasta de destino",
            font=ctk.CTkFont(size=15, weight="bold")
        )
        destino_label.grid(row=0, column=0, padx=16, pady=(14, 6), sticky="w")

        destino_input_frame = ctk.CTkFrame(destino_frame, fg_color="transparent")
        destino_input_frame.grid(row=1, column=0, padx=16, pady=(0, 16), sticky="ew")
        destino_input_frame.grid_columnconfigure(0, weight=1)

        destino_entry = ctk.CTkEntry(
            destino_input_frame,
            textvariable=self.destino_var,
            height=38,
            placeholder_text="Selecione a pasta de destino..."
        )
        destino_entry.grid(row=0, column=0, padx=(0, 10), sticky="ew")

        destino_button = ctk.CTkButton(
            destino_input_frame,
            text="Selecionar",
            width=120,
            height=38,
            command=self.selecionar_pasta_destino
        )
        destino_button.grid(row=0, column=1)

        # Área inferior da tela principal
        bottom_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        bottom_frame.grid(row=4, column=0, padx=24, pady=(4, 24), sticky="ew")
        bottom_frame.grid_columnconfigure(0, weight=1)

        gerar_button = ctk.CTkButton(
            bottom_frame,
            text="Gerar Arquivo",
            height=42,
            width=160,
            font=ctk.CTkFont(size=15, weight="bold"),
            command=self.gerar_arquivo
        )
        gerar_button.grid(row=0, column=1, padx=(12, 0), sticky="e")

    def carregar_tela_configuracoes(self):
        self.limpar_content_frame()
        self.status_var.set("Tela de configurações carregada.")

        frame = ctk.CTkFrame(self.content_frame, corner_radius=18)
        frame.grid(row=0, column=0, padx=24, pady=24, sticky="nsew")
        frame.grid_columnconfigure(0, weight=1)

        titulo = ctk.CTkLabel(
            frame,
            text="Configurações",
            font=ctk.CTkFont(size=26, weight="bold")
        )
        titulo.grid(row=0, column=0, padx=24, pady=(24, 10), sticky="w")

        texto = ctk.CTkLabel(
            frame,
            text="Aqui você poderá adicionar configurações futuras do programa.",
            font=ctk.CTkFont(size=14),
            text_color="gray70"
        )
        texto.grid(row=1, column=0, padx=24, pady=(0, 20), sticky="w")

        voltar_button = ctk.CTkButton(
            frame,
            text="Voltar para Tela Principal",
            width=190,
            height=38,
            command=self.carregar_tela_principal
        )
        voltar_button.grid(row=2, column=0, padx=24, pady=10, sticky="w")

    def alternar_tema(self):
        if self.tema_atual == "dark":
            self.tema_atual = "light"
            ctk.set_appearance_mode("light")
            self.tema_button.configure(text="🌙")
            self.status_var.set("Tema claro ativado.")
        else:
            self.tema_atual = "dark"
            ctk.set_appearance_mode("dark")
            self.tema_button.configure(text="☀️")
            self.status_var.set("Tema escuro ativado.")

    def selecionar_arquivo_origem(self):
        caminho = filedialog.askopenfilename(
            title="Selecionar arquivo de origem",
            filetypes=[
                ("Arquivos Excel", "*.xlsx *.xls"),
                ("Arquivos CSV", "*.csv"),
                ("Todos os arquivos", "*.*")
            ]
        )

        if caminho:
            self.origem_var.set(caminho)
            self.status_var.set("Arquivo de origem selecionado.")

    def selecionar_pasta_destino(self):
        caminho = filedialog.askdirectory(
            title="Selecionar pasta de destino"
        )

        if caminho:
            self.destino_var.set(caminho)
            self.status_var.set("Pasta de destino selecionada.")

    def gerar_arquivo(self):
        origem = self.origem_var.get().strip()
        destino = self.destino_var.get().strip()

        if not origem:
            messagebox.showwarning(
                "Atenção",
                "Selecione o arquivo de origem."
            )
            return

        if not destino:
            messagebox.showwarning(
                "Atenção",
                "Selecione a pasta de destino."
            )
            return

        origem_path = Path(origem)
        destino_path = Path(destino)

        if not origem_path.exists():
            messagebox.showerror(
                "Erro",
                "O arquivo de origem informado não existe."
            )
            return

        if not destino_path.exists():
            messagebox.showerror(
                "Erro",
                "A pasta de destino informada não existe."
            )
            return

        # Aqui entra a lógica real do seu programa
        nome_saida = destino_path / "arquivo_gerado.xlsx"

        self.status_var.set(f"Arquivo gerado com sucesso em: {nome_saida}")

        messagebox.showinfo(
            "Sucesso",
            f"Arquivo gerado com sucesso!\n\nDestino:\n{nome_saida}"
        )


if __name__ == "__main__":
    app = App()
    app.mainloop()
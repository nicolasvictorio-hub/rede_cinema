class CinemaView:

    def __init__(self, cinema_ctrl, filme_ctrl, sessao_ctrl, registro_ctrl):
        self.cinema_ctrl = cinema_ctrl
        self.filme_ctrl = filme_ctrl
        self.sessao_ctrl = sessao_ctrl
        self.registro_ctrl = registro_ctrl

    def iniciar(self):
        while True:
            self._mostrar_menu()
            opcao = input("Escolha uma opção: ").strip()

            if opcao == "1":
                self.solicita_cadastro_cinema()
            elif opcao == "2":
                self.solicita_listagem_cinemas()
            elif opcao == "3":
                self.solicita_cadastro_filme()
            elif opcao == "4":
                self.solicita_listagem_filmes()
            elif opcao == "5":
                self.solicita_criacao_sessao()
            elif opcao == "6":
                self.solicita_listagem_sessoes()
            elif opcao == "7":
                self.solicita_registro_publico()
            elif opcao == "8":
                self.solicita_consulta_publico()
            elif opcao == "0":
                print("\nSaindo do sistema. Até logo!")
                break
            else:
                print("\nOpção inválida! Tente novamente.")

    # --- Cinema ---

    def solicita_cadastro_cinema(self):
        print("\n--- CADASTRAR CINEMA ---")
        nome = self._ler_campo("Nome do cinema: ")
        cidade = self._ler_campo("Cidade: ")
        estado = self._ler_campo("Estado (sigla): ")
        endereco = self._ler_campo("Endereço: ")
        capacidade = self._ler_campo("Capacidade (nº de lugares): ")
        resposta = self.cinema_ctrl.request_cadastrar(nome, cidade, estado, endereco, capacidade)
        self._exibe_resposta(resposta)

    def solicita_listagem_cinemas(self):
        resposta = self.cinema_ctrl.request_listar()
        print("\n--- CINEMAS CADASTRADOS ---")
        if isinstance(resposta, dict) and "erro" in resposta:
            print("Erro:", resposta["erro"])
        elif not resposta:
            print("Nenhum cinema cadastrado.")
        else:
            for c in resposta:
                print(f"  [{c['id']}] {c['nome']} - {c['cidade']}/{c['estado']} | Cap: {c['capacidade']}")

    # --- Filme ---

    def solicita_cadastro_filme(self):
        print("\n--- CADASTRAR FILME ---")
        titulo = self._ler_campo("Título: ")
        duracao = self._ler_campo("Duração (em minutos): ")
        genero = self._ler_campo("Gênero: ")
        diretor = self._ler_campo("Diretor: ")
        elenco = input("Elenco (separe por vírgula): ").strip()
        resposta = self.filme_ctrl.request_cadastrar(titulo, duracao, genero, diretor, elenco)
        self._exibe_resposta(resposta)

    def solicita_listagem_filmes(self):
        resposta = self.filme_ctrl.request_listar()
        print("\n--- FILMES CADASTRADOS ---")
        if isinstance(resposta, dict) and "erro" in resposta:
            print("Erro:", resposta["erro"])
        elif not resposta:
            print("Nenhum filme cadastrado.")
        else:
            for f in resposta:
                print(f"  [{f['id']}] {f['titulo']} ({f['genero']}) - Dir: {f['diretor']} | {f['duracao']} min")

    # --- Sessão ---

    def solicita_criacao_sessao(self):
        print("\n--- CRIAR SESSÃO ---")
        self.solicita_listagem_cinemas()
        self.solicita_listagem_filmes()
        cinema_id = self._ler_campo("ID do cinema: ")
        filme_id = self._ler_campo("ID do filme: ")
        data = self._ler_campo("Data (dd/mm/aaaa): ")
        horario = self._ler_campo("Horário (hh:mm): ")
        resposta = self.sessao_ctrl.request_criar(cinema_id, filme_id, data, horario)
        self._exibe_resposta(resposta)

    def solicita_listagem_sessoes(self):
        resposta = self.sessao_ctrl.request_listar()
        print("\n--- SESSÕES CADASTRADAS ---")
        if isinstance(resposta, dict) and "erro" in resposta:
            print("Erro:", resposta["erro"])
        elif not resposta:
            print("Nenhuma sessão cadastrada.")
        else:
            for s in resposta:
                print(f"  [{s['id']}] Cinema ID: {s['cinema_id']} | Filme ID: {s['filme_id']} | {s['data']} às {s['horario']}")

    # --- Registro de Público ---

    def solicita_registro_publico(self):
        print("\n--- REGISTRAR PÚBLICO ---")
        self.solicita_listagem_sessoes()
        sessao_id = self._ler_campo("ID da sessão: ")
        quantidade = self._ler_campo("Quantidade de público: ")
        resposta = self.registro_ctrl.request_registrar(sessao_id, quantidade)
        self._exibe_resposta(resposta)

    def solicita_consulta_publico(self):
        print("\n--- CONSULTAR PÚBLICO ---")
        print("[1] Por sessão")
        print("[2] Por cinema")
        print("[3] Por filme")
        opcao = input("Opção: ").strip()

        if opcao == "1":
            sessao_id = self._ler_campo("ID da sessão: ")
            resposta = self.registro_ctrl.request_total_por_sessao(sessao_id)
            if "erro" in resposta:
                print("Erro:", resposta["erro"])
            else:
                print(f"\nTotal de público na sessão {resposta['sessao_id']}: {resposta['total']} pessoas")

        elif opcao == "2":
            self.solicita_listagem_cinemas()
            cinema_id = self._ler_campo("ID do cinema: ")
            resposta = self.registro_ctrl.request_total_por_cinema(cinema_id)
            if "erro" in resposta:
                print("Erro:", resposta["erro"])
            else:
                print(f"\nTotal de público no cinema {resposta['cinema_id']}: {resposta['total']} pessoas")

        elif opcao == "3":
            self.solicita_listagem_filmes()
            filme_id = self._ler_campo("ID do filme: ")
            resposta = self.registro_ctrl.request_total_por_filme(filme_id)
            if "erro" in resposta:
                print("Erro:", resposta["erro"])
            else:
                print(f"\nTotal de público no filme {resposta['filme_id']}: {resposta['total']} pessoas")
        else:
            print("Opção inválida!")

    # --- Utilitários ---

    def _exibe_resposta(self, resposta):
        if "erro" in resposta:
            print("Erro:", resposta["erro"])
        else:
            print(">>", resposta.get("mensagem", resposta))

    def _ler_campo(self, label):
        while True:
            valor = input(label).strip()
            if valor:
                return valor
            print("   Campo obrigatório! Tente novamente.")

    def _mostrar_menu(self):
        print("\n" + "=" * 45)
        print("     SISTEMA DE REDE DE CINEMAS")
        print("=" * 45)
        print("  [1] Cadastrar Cinema")
        print("  [2] Listar Cinemas")
        print("  [3] Cadastrar Filme")
        print("  [4] Listar Filmes")
        print("  [5] Criar Sessão")
        print("  [6] Listar Sessões")
        print("  [7] Registrar Público")
        print("  [8] Consultar Público")
        print("  [0] Sair")
        print("=" * 45)

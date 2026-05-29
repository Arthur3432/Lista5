class Tarefa:
    tarefas = []

    def __init__(self, titulo, descricao):
        self.titulo = titulo
        self.descricao = descricao
        self.concluido = False
        Tarefa.tarefas.append(self)

    def __str__(self):
        status = "valido" if self.concluido else "Não valido"
        return f'{status} {self.titulo} - {self.descricao}'

    @classmethod
    def listar_tarefas(cls):
        print("\n--- Lista de Tarefas ---")
        for tarefa in cls.tarefas:
            print(tarefa)

    
    @classmethod
    def quantidade_tarefas(cls):
        return f"Quantidade total de tarefas: {len(cls.tarefas)}"


class Pessoa:
    def __init__(self, nome, idade, profissao):
        self.nome = nome
        self.idade = idade
        self.profissao = profissao

    
    def __str__(self):
        return f" Nome: {self.nome} | Idade: {self.idade} | Profissão: {self.profissao}"

    
    def aniversario(self):
        self.idade += 1
        print(f" Parabéns! {self.nome} completou {self.idade} anos!")





tarefa_01 = Tarefa('Corrigir provas', 'Corrigir provas 01')
tarefa_02 = Tarefa('Estudar Python', 'Estudar orientação a objetos')
tarefa_03 = Tarefa('Academia', 'Treino de pernas')

Tarefa.listar_tarefas()
print(Tarefa.quantidade_tarefas())

print("-" * 40)


pessoa_01 = Pessoa("Ana Silva", 25, "Engenheira")
pessoa_02 = Pessoa("Lucas Oliveira", 30, "Designer")


print(pessoa_01)
print(pessoa_02)


pessoa_01.aniversario()

print(f"Nova idade de {pessoa_01.nome}: {pessoa_01.idade}")
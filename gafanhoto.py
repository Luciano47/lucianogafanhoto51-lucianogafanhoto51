#!/usr/bin/env python3
"""Gafanhoto — programa de estudos do aluno.

Registra matérias e notas, calcula a média geral, mostra a situação
de cada matéria e quanto falta para atingir a meta.

Como rodar:  python3 gafanhoto.py
Autoteste:   python3 gafanhoto.py --teste
"""
import sys

META_PADRAO = 7.0


class Aluno:
    def __init__(self, nome, meta=META_PADRAO):
        self.nome = nome
        self.meta = meta
        self.notas = {}  # materia -> lista de notas

    def registrar(self, materia, nota):
        if not 0 <= nota <= 10:
            raise ValueError("nota deve estar entre 0 e 10")
        self.notas.setdefault(materia, []).append(nota)

    def media_materia(self, materia):
        notas = self.notas.get(materia, [])
        return sum(notas) / len(notas) if notas else 0.0

    def media_geral(self):
        todas = [n for notas in self.notas.values() for n in notas]
        return sum(todas) / len(todas) if todas else 0.0

    def situacao(self, materia):
        return "aprovado ✅" if self.media_materia(materia) >= self.meta else "recuperação ⚠️"

    def falta_para_meta(self):
        return max(0.0, self.meta - self.media_geral())


def demo():
    aluno = Aluno("Luciano", meta=7.0)
    dados = {
        "Python": [8.5, 9.0, 7.5],
        "PHP": [7.0, 8.0],
        "C++": [6.0, 7.5, 8.0],
        "Ciência de Dados": [9.0, 8.5],
    }
    for materia, notas in dados.items():
        for nota in notas:
            aluno.registrar(materia, nota)

    print(f"🦗 Gafanhoto — estudos de {aluno.nome} (meta: {aluno.meta:.1f})\n")
    for materia in aluno.notas:
        media = aluno.media_materia(materia)
        print(f"   {materia:<18} média {media:5.2f}  {aluno.situacao(materia)}")
    print(f"\n📊 Média geral: {aluno.media_geral():.2f}")
    falta = aluno.falta_para_meta()
    if falta == 0:
        print("🎉 Meta atingida! Continue assim, gafanhoto!")
    else:
        print(f"🎯 Faltam {falta:.2f} pontos de média para a meta.")
    return aluno


def teste():
    aluno = Aluno("Teste", meta=7.0)
    aluno.registrar("Python", 8.0)
    aluno.registrar("Python", 10.0)
    aluno.registrar("PHP", 5.0)
    assert aluno.media_materia("Python") == 9.0
    assert aluno.media_materia("Inexistente") == 0.0
    assert abs(aluno.media_geral() - 23 / 3) < 1e-9
    assert "aprovado" in aluno.situacao("Python")
    assert "recuperação" in aluno.situacao("PHP")
    assert aluno.falta_para_meta() == 0.0
    try:
        aluno.registrar("Python", 11)
        raise AssertionError("nota inválida deveria falhar")
    except ValueError:
        pass
    print("OK - gafanhoto.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        teste()
    else:
        demo()

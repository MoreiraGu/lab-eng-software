class Aluno {
  #notas = [];

  constructor(nome) {
    this.nome = nome;
  }

  adicionarNota(nota) {
    if (nota < 0 || nota > 10) {
      throw new Error("nota invalida");
    }
    this.#notas.push(nota);
  }

  media() {
    if (this.#notas.length === 0) {
      return 0;
    }
    return this.#notas.reduce((a, b) => a + b, 0) / this.#notas.length;
  }
}

module.exports = { Aluno };

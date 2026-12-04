class Livro {
  constructor(titulo) {
    this.titulo = titulo;
    this.disponivel = true;
  }
}

class Usuario {
  constructor(nome) {
    this.nome = nome;
    this.emprestimos = [];
  }
}

class Emprestimo {
  constructor(usuario, livro) {
    this.usuario = usuario;
    this.livro = livro;
    livro.disponivel = false;
    usuario.emprestimos.push(this);
  }
}

module.exports = { Livro, Usuario, Emprestimo };

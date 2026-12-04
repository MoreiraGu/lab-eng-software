class Produto {
  #preco;

  constructor(nome, preco) {
    this.nome = nome;
    this.#preco = preco;
  }

  get preco() {
    return this.#preco;
  }
}

class ItemPedido {
  constructor(produto, quantidade) {
    this.produto = produto;
    this.quantidade = quantidade;
  }

  subtotal() {
    return this.produto.preco * this.quantidade;
  }
}

module.exports = { Produto, ItemPedido };

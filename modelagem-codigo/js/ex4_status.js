const STATUS = ["criado", "pago", "enviado", "entregue"];

class Pedido {
  #status = "criado";

  constructor(numero) {
    this.numero = numero;
  }

  get status() {
    return this.#status;
  }

  atualizarStatus(novo) {
    if (STATUS.indexOf(novo) !== STATUS.indexOf(this.#status) + 1) {
      throw new Error("transicao invalida");
    }
    this.#status = novo;
  }
}

module.exports = { Pedido };

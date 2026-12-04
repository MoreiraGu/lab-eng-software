const test = require("node:test");
const assert = require("node:assert");
const { Livro, Usuario, Emprestimo } = require("./ex1_biblioteca");
const { Produto, ItemPedido } = require("./ex2_pedido");
const { Aluno } = require("./ex3_aluno");
const { Pedido } = require("./ex4_status");

test("emprestimo", () => {
  const livro = new Livro("Dom Casmurro");
  const usuario = new Usuario("Ana");
  new Emprestimo(usuario, livro);
  assert.strictEqual(livro.disponivel, false);
  assert.strictEqual(usuario.emprestimos.length, 1);
});

test("subtotal", () => {
  assert.strictEqual(new ItemPedido(new Produto("Caneta", 2.5), 4).subtotal(), 10);
});

test("preco protegido", () => {
  const produto = new Produto("Caneta", 2.5);
  assert.throws(() => {
    "use strict";
    produto.preco = 0;
  });
});

test("media sem notas", () => {
  assert.strictEqual(new Aluno("Ana").media(), 0);
});

test("media", () => {
  const aluno = new Aluno("Ana");
  aluno.adicionarNota(8);
  aluno.adicionarNota(6);
  assert.strictEqual(aluno.media(), 7);
});

test("nota invalida", () => {
  assert.throws(() => new Aluno("Ana").adicionarNota(11));
});

test("status em ordem", () => {
  const pedido = new Pedido(1);
  pedido.atualizarStatus("pago");
  assert.strictEqual(pedido.status, "pago");
});

test("status pulando etapa", () => {
  assert.throws(() => new Pedido(1).atualizarStatus("entregue"));
});

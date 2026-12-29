"""Regressao dos botoes Editar que dependiam da selecao atual da tabela."""
from __future__ import annotations

from PySide6.QtWidgets import QPushButton

from app.ui.main_window import ClientsPage, ProductsPage, SuppliersPage, UsersPage


def _click_edit(page, table_widget, object_name):
    button = page.table.cellWidget(0, table_widget).findChild(QPushButton, object_name)
    assert button is not None
    button.click()


def test_cliente_editar_usa_linha_do_botao(qapp, db, monkeypatch):
    db.execute("INSERT INTO clients(name, created_at) VALUES (?, ?)", ("Cliente Teste", "2026-01-01"))
    page = ClientsPage(db)
    page.show()
    opened = []
    monkeypatch.setattr(page, "edit_item", lambda row=None: opened.append(row))

    _click_edit(page, 7, "ClientRowEditButton")

    assert opened == [0]


def test_fornecedor_editar_usa_linha_do_botao(qapp, db, monkeypatch):
    db.execute(
        "INSERT INTO suppliers(fantasy_name, created_at) VALUES (?, ?)",
        ("Fornecedor Teste", "2026-01-01"),
    )
    page = SuppliersPage(db)
    page.show()
    opened = []
    monkeypatch.setattr(page, "edit_item", lambda row=None: opened.append(row))

    _click_edit(page, 5, "SupplierEditButton")

    assert opened == [0]


def test_usuario_editar_usa_linha_do_botao(qapp, db, monkeypatch):
    page = UsersPage(db)
    page.show()
    opened = []
    monkeypatch.setattr(page, "edit_user", lambda row=None: opened.append(row))

    _click_edit(page, 6, "UserEditButton")

    assert opened == [0]


def test_produto_excluir_usa_linha_do_botao(qapp, db, user, product_factory, monkeypatch):
    product_factory("7890000000001", "Produto Teste")
    page = ProductsPage(db, user)
    page.show()
    deleted = []
    monkeypatch.setattr(page, "delete_item", lambda row=None: deleted.append(row))

    _click_edit(page, 8, "ProductRowDeleteButton")

    assert deleted == [0]

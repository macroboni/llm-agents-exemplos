from triagem import limpar_categoria


def test_limpar_categoria():
    assert limpar_categoria(" REDE ")  == "rede"      
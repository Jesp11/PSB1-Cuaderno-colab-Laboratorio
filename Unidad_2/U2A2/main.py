from Scanner import Scanner
from Token import Token
from TokenTypes import TokenType


CODIGO_PRUEBA = """# Programa de prueba para el analizador léxico
x = 10 + 5 - 2 * 3 / 1 % 4;
lista = [1, 2.5, 3];
bloque = {color: rojo, dir: norte};
avanzar(100);

si (x == 10 y x != 0) o !(x < 5) entonces
    escribir "Condición verdadera"
sino
    retroceder(x)
fin_si

mientras x >= 1 y x <= 20
    x = x - 1
fin_mientras

para i = 0; i > 10; i = i + 1
    derecha(90)
fin_para

repetir 4
    avanzar(50)
fin_repetir
objeto.propiedad
"""


def clasificar_token(token: Token) -> str:
    """Clasifica un token utilizando los métodos auxiliares de la clase Token."""
    if token.is_arithmetic_operator():
        return "Operador aritmético"
    if token.is_assignment_operator():
        return "Operador de asignación"
    if token.is_comparison_operator():
        return "Operador de comparación"
    if token.is_logical_operator():
        return "Operador lógico"
    if token.is_delimiter():
        return "Delimitador"
    if token.is_grouping():
        return "Símbolo de agrupación"
    if token.is_closing_keyword():
        return "Palabra clave de cierre"
    if token.is_keyword():
        return "Palabra clave de control"
    if token.is_sentece():
        return "Instrucción Turtle"
    if token.is_numeric():
        return "Número"
    if token.is_string():
        return "Cadena"
    if token.is_boolean():
        return "Booleano"
    if token.is_color():
        return "Color"
    if token.is_direction():
        return "Dirección"
    if token.is_identifier():
        return "Identificador"
    if token.is_comment():
        return "Comentario"
    if token.is_eof():
        return "Fin de archivo"
    return "Otro"


def ejecutar_pruebas_validadores():
    """Valida exhaustivamente la integración de Scanner, TokenType y métodos auxiliares de Token."""
    # 1. Operadores aritméticos (+, -, *, /, %)
    tokens_arit = Scanner("+ - * / %").scan_tokens()
    metodos_arit = [
        ("+", TokenType.SUMA, lambda t: t.is_suma()),
        ("-", TokenType.RESTA, lambda t: t.is_resta()),
        ("*", TokenType.MULTIPLICACION, lambda t: t.is_multiplicacion()),
        ("/", TokenType.DIVISION, lambda t: t.is_division()),
        ("%", TokenType.MODULO, lambda t: t.is_modulo()),
    ]
    for i, (lexema, tipo, validador) in enumerate(metodos_arit):
        tok = tokens_arit[i]
        assert tok.type == tipo and tok.value == lexema, f"Fallo en token aritmético {lexema}: {tok}"
        assert tok.is_operator(), f"{tok} debe ser operador"
        assert tok.is_arithmetic_operator(), f"{tok} debe ser operador aritmético"
        assert validador(tok), f"Validador específico falló para {tok}"

    # Verificar que '=' es asignación y NO operador aritmético
    tok_asig = Scanner("=").scan_tokens()[0]
    assert tok_asig.is_asignacion() and tok_asig.is_assignment_operator()
    assert not tok_asig.is_arithmetic_operator(), "'=' no debe clasificarse como operador aritmético"

    # 2. Operadores de comparación (==, !=, <, >, <=, >=)
    tokens_comp = Scanner("== != < > <= >=").scan_tokens()
    metodos_comp = [
        ("==", TokenType.IGUAL, lambda t: t.is_igual()),
        ("!=", TokenType.DIFERENTE, lambda t: t.is_diferente()),
        ("<", TokenType.MENOR, lambda t: t.is_menor()),
        (">", TokenType.MAYOR, lambda t: t.is_mayor()),
        ("<=", TokenType.MENOR_IGUAL, lambda t: t.is_menor_igual()),
        (">=", TokenType.MAYOR_IGUAL, lambda t: t.is_mayor_igual()),
    ]
    for i, (lexema, tipo, validador) in enumerate(metodos_comp):
        tok = tokens_comp[i]
        assert tok.type == tipo and tok.value == lexema, f"Fallo en token comparación {lexema}: {tok}"
        assert tok.is_operator(), f"{tok} debe ser operador"
        assert tok.is_comparison_operator(), f"{tok} debe ser operador de comparación"
        assert validador(tok), f"Validador específico falló para {tok}"

    # 3. Operadores lógicos (y, o, !, no)
    tokens_log = Scanner("y o ! no").scan_tokens()
    metodos_log = [
        ("y", TokenType.AND, lambda t: t.is_and()),
        ("o", TokenType.OR, lambda t: t.is_or()),
        ("!", TokenType.NOT, lambda t: t.is_not()),
        ("no", TokenType.NOT, lambda t: t.is_not()),
    ]
    for i, (lexema, tipo, validador) in enumerate(metodos_log):
        tok = tokens_log[i]
        assert tok.type == tipo and tok.value == lexema, f"Fallo en token lógico {lexema}: {tok}"
        assert tok.is_operator(), f"{tok} debe ser operador"
        assert tok.is_logical_operator(), f"{tok} debe ser operador lógico"
        assert validador(tok), f"Validador específico falló para {tok}"

    # 4. Delimitadores (, . ; :) y símbolos de agrupación (( ) { } [ ])
    tokens_delim = Scanner(", . ; :").scan_tokens()
    metodos_delim = [
        (",", TokenType.COMA, lambda t: t.is_coma()),
        (".", TokenType.PUNTO, lambda t: t.is_punto()),
        (";", TokenType.PUNTO_COMA, lambda t: t.is_punto_coma()),
        (":", TokenType.DOSPUNTOS, lambda t: t.is_dos_puntos()),
    ]
    for i, (lexema, tipo, validador) in enumerate(metodos_delim):
        tok = tokens_delim[i]
        assert tok.type == tipo and tok.value == lexema, f"Fallo en delimitador {lexema}: {tok}"
        assert tok.is_delimiter(), f"{tok} debe ser delimitador"
        assert validador(tok), f"Validador específico falló para {tok}"

    tokens_agrup = Scanner("( ) { } [ ]").scan_tokens()
    metodos_agrup = [
        ("(", TokenType.PAREN_IZQ, lambda t: t.is_paren_izq()),
        (")", TokenType.PAREN_DER, lambda t: t.is_paren_der()),
        ("{", TokenType.LLAVE_IZQ, lambda t: t.is_llave_izq()),
        ("}", TokenType.LLAVE_DER, lambda t: t.is_llave_der()),
        ("[", TokenType.CORCHETE_IZQ, lambda t: t.is_corchete_izq()),
        ("]", TokenType.CORCHETE_DER, lambda t: t.is_corchete_der()),
    ]
    for i, (lexema, tipo, validador) in enumerate(metodos_agrup):
        tok = tokens_agrup[i]
        assert tok.type == tipo and tok.value == lexema, f"Fallo en agrupador {lexema}: {tok}"
        assert tok.is_grouping(), f"{tok} debe ser símbolo de agrupación"
        assert validador(tok), f"Validador específico falló para {tok}"

    # 5. Palabras clave de cierre (fin_si, fin_mientras, fin_para, fin_repetir)
    tokens_cierre = Scanner("fin_si fin_mientras fin_para fin_repetir").scan_tokens()
    metodos_cierre = [
        ("fin_si", TokenType.FIN_SI, lambda t: t.is_end_if()),
        ("fin_mientras", TokenType.FIN_MIENTRAS, lambda t: t.is_end_while()),
        ("fin_para", TokenType.FIN_PARA, lambda t: t.is_end_for()),
        ("fin_repetir", TokenType.FIN_REPETIR, lambda t: t.is_end_repeat()),
    ]
    for i, (lexema, tipo, validador) in enumerate(metodos_cierre):
        tok = tokens_cierre[i]
        assert tok.type == tipo and tok.value == lexema, f"Fallo en palabra clave de cierre {lexema}: {tok}"
        assert tok.is_keyword(), f"{tok} debe ser palabra clave"
        assert tok.is_closing_keyword(), f"{tok} debe ser palabra clave de cierre"
        assert validador(tok), f"Validador específico falló para {tok}"

    print("Todas las pruebas unitarias de Scanner, TokenType y Token pasaron correctamente.")


def main():
    print("=== EJECUTANDO PRUEBAS DE VALIDACIÓN ===")
    ejecutar_pruebas_validadores()

    print("\n=== ESCANEO DE CÓDIGO DE PRUEBA COMPLETO ===")
    scanner = Scanner(CODIGO_PRUEBA)
    tokens = scanner.scan_tokens()

    for token in tokens:
        if token.type == TokenType.NUEVA_LINEA:
            continue
        categoria = clasificar_token(token)
        print(f"{token!s:<55} -> {categoria}")

    print(f"\nTotal de tokens generados (incluyendo saltos de línea y EOF): {len(tokens)}")


if __name__ == "__main__":
    main()

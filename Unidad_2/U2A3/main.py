from Scanner import Scanner
from error_handler import ErrorHandler
from error_reporter import ErrorReporter


def ejecutar_analisis(titulo: str, code: str):
    print(f"\n--- {titulo} ---")

    # 1. Instanciar el manejador de errores
    error_handler = ErrorHandler()

    # 2. Instanciar el Scanner pasando el error_handler
    scanner = Scanner(code, error_handler)

    # 3. Escanear tokens
    tokens = scanner.scan_tokens()

    # 4. Mostrar tokens reconocidos
    print("\n=== TOKENS GENERADOS ===")
    for token in tokens:
        print(token)

    # 5. Imprimir errores y advertencias formateados con contexto de código
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        source_code=code
    )

    # 6. Resumen de estado
    if error_handler.has_errores:
        print("\n⚠️  El análisis léxico encontró errores. La ejecución posterior se ha detenido.")
    else:
        print("\n✅ Análisis léxico completado sin errores.")


def main():
    codigo_con_errores = (
        "// Prueba con errores léxicos y preservación de tabuladores\n"
        "avanzar(100);\n"
        "\tx = 10 + 5 @ 2;\n"
        "pi = 3.14.15;\n"
        'saludo = "Hola\\qMundo";\n'
        "si x == 15 entonces\n"
        '\tescribir "Cadena sin cerrar\n'
        "fin_si\n"
    )

    codigo_valido = (
        "// Programa válido sin errores léxicos\n"
        "si verdadero entonces\n"
        "\tavanzar(100);\n"
        "\tderecha(90);\n"
        "fin_si\n"
    )

    ejecutar_analisis("INICIANDO ANÁLISIS LÉXICO (CASO CON ERRORES)", codigo_con_errores)
    ejecutar_analisis("INICIANDO ANÁLISIS LÉXICO (CASO VÁLIDO)", codigo_valido)


if __name__ == "__main__":
    main()

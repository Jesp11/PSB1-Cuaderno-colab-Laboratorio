from TokenTypes import TokenType
from Token import Token
from typing import List, Dict, Any

class Scanner:
    def __init__(self, fuente: str):
        self.fuente = fuente
        self.tokens: List[Token] = []
        self.inicio = 0
        self.actual = 0
        self.linea = 1
        self.columna = 1
        self.posicion = 0

        # Palabras clave y sus correspondientes tipos de token
        self.keywords: Dict[str, TokenType] = {
            'si': TokenType.SI,
            'sino': TokenType.SINO,
            'entonces': TokenType.ENTONCES,
            'fin_si': TokenType.FIN_SI,
            'mientras': TokenType.MIENTRAS,
            'fin_mientras': TokenType.FIN_MIENTRAS,
            'para': TokenType.PARA,
            'fin_para': TokenType.FIN_PARA,
            'repetir': TokenType.REPETIR,
            'fin_repetir': TokenType.FIN_REPETIR,
            'funcion': TokenType.FUNCION,
            'verdadero': TokenType.BOOLEANO,
            'falso': TokenType.BOOLEANO,
            'y': TokenType.AND,
            'o': TokenType.OR,
            'no': TokenType.NOT,
        }

        # Instrucciones específicas de turtle
        self.turtle_instructions = {
            'avanzar', 'retroceder', 'derecha', 'izquierda', 'posicionar', 'poner_x', 'poner_y', 'circulo', 'velocidad',
            'bajar_lapiz', 'levantar_lapiz', 'grosor_lapiz', 'color_lapiz', 'rellenar_color', 'comenzar_relleno',
            'terminar_relleno', 'reiniciar', 'limpiar', 'escribir', 'mostrar_tortuga', 'ocultar_tortuga', 'forma',
            'posicion', 'coord_x', 'coord_y', 'direccion', 'distancia', 'grados', 'radianes', 'esta_bajado', 'color',
            'es_visible', 'girar', 'grosor'
        }

        # Colores predefinidos
        self.colors = {
            'rojo', 'azul', 'verde', 'amarillo', 'negro', 'blanco', 'naranja', 'morado', 'rosa', 'gris', 'marron', 'cyan'
        }

        # Direcciones predefinidas
        self.directions = {
            'norte', 'sur', 'este', 'oeste'
        }

    def scan_tokens(self) -> List[Token]:
        """Escanea todo el código fuente y devuelve una lista de tokens"""
        while not self.is_at_end():
            self.inicio = self.actual
            self.scan_token()
        
        # Añadir token de fin de archivo
        self.inicio = self.actual
        self.add_token(TokenType.EOF, "")
        return self.tokens

    def scan_token(self):
        """Procesa el siguiente símbolo"""
        c = self.advance()
        
        # Tokens de un solo caracter
        if c == '(':
            self.add_token(TokenType.PAREN_IZQ)
        elif c == ')':
            self.add_token(TokenType.PAREN_DER)
        elif c == '{':
            self.add_token(TokenType.LLAVE_IZQ)
        elif c == '}':
            self.add_token(TokenType.LLAVE_DER)
        elif c == '[':
            self.add_token(TokenType.CORCHETE_IZQ)
        elif c == ']':
            self.add_token(TokenType.CORCHETE_DER)
        elif c == ',':
            self.add_token(TokenType.COMA)
        elif c == '.':
            self.add_token(TokenType.PUNTO)
        elif c == ';':
            self.add_token(TokenType.PUNTO_COMA)
        elif c == ':':
            self.add_token(TokenType.DOSPUNTOS)
        elif c == '?':
            self.add_token(TokenType.PREGUNTA)
        elif c == '&':
            self.add_token(TokenType.AMPERSAND)
            
        # Operadores de uno o dos caracteres
        elif c == '=':
            self.add_token(TokenType.IGUAL if self.match('=') else TokenType.ASIGNACION)
        elif c == '!':
            self.add_token(TokenType.DIFERENTE if self.match('=') else TokenType.NOT)
        elif c == '<':
            self.add_token(TokenType.MENOR_IGUAL if self.match('=') else TokenType.MENOR)
        elif c == '>':
            self.add_token(TokenType.MAYOR_IGUAL if self.match('=') else TokenType.MAYOR)
        elif c == '+':
            self.add_token(TokenType.SUMA)
        elif c == '-':
            self.add_token(TokenType.RESTA)
        elif c == '*':
            self.add_token(TokenType.MULTIPLICACION)
        elif c == '/':
            self.add_token(TokenType.DIVISION)
        elif c == '%':
            self.add_token(TokenType.MODULO)
            
        # Espacios en blanco
        elif c in ' \t\r':
            pass  # Ignorar espacios en blanco
            
        # Nueva línea
        elif c == '\n':
            self.add_token(TokenType.NUEVA_LINEA)
            self.linea += 1
            self.columna = 1

        # Comentarios de una línea
        elif c == '#':
            self.comment()
            
        # Cadenas de texto
        elif c == '"':
            self.string()
            
        # Números
        elif c.isdigit():
            self.number()
            
        # Identificadores y palabras clave
        elif c.isalpha() or c == '_':
            self.identifier()
            
        else:
            # Carácter no reconocido, por el momento el error lo gestionara el scanner
            raise Exception(f"Carácter no reconocido '{c}' en linea {self.linea}, columna {self.columna}")

    def add_token(self, token_type: TokenType, value: Any = None):
        """Añade un nuevo token a la lista"""
        if value is None:
            value = self.fuente[self.inicio:self.actual]
            
        # Calcular la columna exacta de inicio del lexema
        columna = self.columna - (self.actual - self.inicio)
        
        self.tokens.append(Token(
            type=token_type,
            value=value,
            linea=self.linea,
            columna=columna,
            posicion=self.inicio
        ))

    def advance(self) -> str:
        """Devuelve el siguiente carácter a analizar y avanza la posición"""
        if self.is_at_end():
            return '\0'
        
        c = self.fuente[self.actual]
        self.actual += 1
        self.columna += 1
        self.posicion += 1
        return c

    def is_at_end(self) -> bool:
        """Verifica si se ha llegado al final del código fuente"""
        return self.actual >= len(self.fuente)

    def number(self):
        """Procesa un número (entero o decimal)"""
        while self.peek().isdigit():
            self.advance()
            
        # Parte decimal
        if self.peek() == '.' and self.peek_next().isdigit():
            self.advance() # Consume el punto
            while self.peek().isdigit():
                self.advance()
                
        text = self.fuente[self.inicio:self.actual]
        value = float(text) if '.' in text else int(text)
        self.add_token(TokenType.NUMERO, value)

    def string(self):
        """Procesa una cadena de texto entre comillas"""
        while self.peek() != '"' and not self.is_at_end():
            if self.peek() == '\n':
                self.linea += 1
                self.columna = 0
            self.advance()
            
        if self.is_at_end():
            raise Exception("Cadena sin terminar")
            
        self.advance() # Consume la comilla de cierre
        
        # Extraer el valor sin las comillas
        value = self.fuente[self.inicio+1:self.actual-1]
        self.add_token(TokenType.CADENA, value)

    def identifier(self):
        """Procesa identificadores, palabras clave, instrucciones turtle, colores y direcciones"""
        while self.peek().isalnum() or self.peek() == '_':
            self.advance()

        text = self.fuente[self.inicio:self.actual]

        if text in self.keywords:
            token_type = self.keywords[text]
            if token_type == TokenType.BOOLEANO:
                self.add_token(token_type, text == 'verdadero')
            else:
                self.add_token(token_type, text)
        elif text in self.turtle_instructions:
            self.add_token(TokenType.SENTENCIA, text)
        elif text in self.colors:
            self.add_token(TokenType.COLOR, text)
        elif text in self.directions:
            self.add_token(TokenType.DIRECCION, text)
        else:
            self.add_token(TokenType.ID, text)

    def comment(self):
        """Procesa comentarios de una línea iniciados con '#'"""
        while self.peek() != '\n' and not self.is_at_end():
            self.advance()
        text = self.fuente[self.inicio:self.actual]
        self.add_token(TokenType.COMENTARIO, text)

    def peek(self) -> str:
        """Mira el siguiente carácter sin consumirlo"""
        if self.is_at_end():
            return '\0'
        return self.fuente[self.actual]

    def peek_next(self) -> str:
        """Mira el carácter después del siguiente sin consumirlo"""
        if self.actual + 1 >= len(self.fuente):
            return '\0'
        return self.fuente[self.actual + 1]

    def match(self, expected: str) -> bool:
        """Verifica si el siguiente caracter coincide con respecto al esperado"""
        if self.is_at_end():
            return False
        if self.fuente[self.actual] != expected:
            return False
        self.actual += 1
        self.columna += 1
        self.posicion += 1
        return True

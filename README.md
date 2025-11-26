# Calculadora Científica em Python

Uma calculadora científica funcional com interface gráfica, desenvolvida em Python usando a biblioteca tkinter.

## Recursos

### Operações Básicas
- Adição (+)
- Subtração (-)
- Multiplicação (×)
- Divisão (÷)
- Porcentagem (%)

### Funções Científicas
- **Trigonométricas**: sin, cos, tan (suporte para graus e radianos)
- **Funções inversas**: asin, acos, atan (modo 2nd)
- **Potências**: x², x³, xʸ
- **Raízes**: √ (raiz quadrada), ∛ (raiz cúbica), ʸ√x (raiz n-ésima)
- **Logaritmos**: log (base 10), ln (natural)
- **Exponenciais**: eˣ, 10ˣ
- **Fatorial**: n!
- **Inverso**: 1/x
- **Constantes**: π (pi), e (número de Euler)

### Funções de Memória
- MC: Limpar memória
- MR: Recuperar valor da memória
- M+: Adicionar à memória
- M-: Subtrair da memória

### Características Adicionais
- Alternar entre graus (DEG) e radianos (RAD)
- Suporte a entrada por teclado
- Interface gráfica intuitiva e moderna
- Tratamento de erros com mensagens claras

## Como Executar

### Pré-requisitos
- Python 3.x instalado
- tkinter (geralmente já vem instalado com Python)

### Execução
```bash
python calculadora.py
```

Ou, para tornar o arquivo executável (Linux/Mac):
```bash
chmod +x calculadora.py
./calculadora.py
```

## Atalhos de Teclado
- **Enter**: Calcular resultado
- **Escape**: Limpar display
- **Backspace**: Apagar último caractere
- **Números e operadores**: Entrada direta

## Captura de Tela

![Calculadora Científica](https://github.com/user-attachments/assets/bd8e862b-2ef1-4b76-9765-40d63ea34ad4)

## Estrutura do Projeto
```
python-examp/
├── calculadora.py      # Código principal da calculadora
├── requirements.txt    # Dependências (apenas bibliotecas padrão)
└── README.md          # Este arquivo
```

## Tecnologias Utilizadas
- **Python 3**: Linguagem de programação
- **tkinter**: Biblioteca para interface gráfica
- **math**: Biblioteca para funções matemáticas

## Licença
Este projeto é de código aberto e pode ser usado e modificado livremente.

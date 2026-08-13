# Validador de Primeiro Dígito Verificador de CPF

Script em Python que calcula o **primeiro dígito verificador** de um CPF a partir dos seus nove primeiros números, usando o algoritmo oficial de validação (módulo 11).

## 📋 Descrição

O CPF (Cadastro de Pessoas Físicas) possui 11 dígitos, sendo os dois últimos "dígitos verificadores" — números calculados matematicamente a partir dos nove primeiros, usados para validar se o CPF é consistente.

Este script:

1. Recebe os nove primeiros dígitos do CPF via terminal
2. Remove pontuação (pontos e traços), caso o usuário digite com formatação
3. Multiplica cada dígito por um peso decrescente (de 10 a 2)
4. Soma os resultados e aplica a fórmula do módulo 11
5. Exibe o primeiro dígito verificador calculado

## ⚙️ Como funciona o algoritmo

Para cada um dos nove primeiros dígitos do CPF, multiplica-se o dígito por um peso, começando em 10 e diminuindo até 2:

```
dígito[0] × 10 + dígito[1] × 9 + dígito[2] × 8 + ... + dígito[8] × 2
```

O resultado da soma é multiplicado por 10 e o resto da divisão por 11 é obtido:

```
verificador = (soma × 10) % 11
```

Se o resultado for maior que 9, o dígito verificador é considerado **0**.

## 🚀 Como executar

Certifique-se de ter o Python 3 instalado, depois rode:

```bash
python main.py
```

O terminal vai pedir os nove primeiros dígitos do CPF:

```
Digite os noves primeiros digitos do seu CPF: 123456789
O primeiro dígito do seu CPF é: 0
```

> Você pode digitar com ou sem pontuação (`123456789` ou `123.456.789`) — o script remove pontos e traços automaticamente.

## 🗂️ Estrutura do código

| Função | Responsabilidade |
|---|---|
| `limpar()` | Limpa o terminal antes de iniciar (compatível com Windows e Linux/Mac) |
| `criacao_lista(nove_primeiros)` | Converte a entrada em lista de inteiros e multiplica cada dígito pelo peso correspondente |
| `verificacao(lista_multiplicada)` | Soma os valores multiplicados, aplica a fórmula do módulo 11 e exibe o resultado |
| `main()` | Orquestra a execução do programa |

## 📌 Requisitos

- Python 3.6 ou superior
- Nenhuma dependência externa (usa apenas a biblioteca padrão `os`)

## 🔧 Possíveis melhorias futuras

- [ ] Calcular também o **segundo dígito verificador**, validando o CPF completo
- [ ] Validar se a entrada contém exatamente 9 dígitos numéricos antes de processar
- [ ] Tratar erros de entrada (ex: letras digitadas por engano)
- [ ] Transformar em função reutilizável para importar em outros projetos
- [ ] Adicionar testes automatizados (ex: `pytest`)

## 📝 Licença

Projeto livre para fins de estudo e prática.
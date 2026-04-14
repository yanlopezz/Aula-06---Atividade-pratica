"""
Módulo para calcular a média de notas com validação e tratamento de erros.
"""

# Constantes
NOTA_MINIMA = 0
NOTA_MAXIMA = 10
MEDIA_APROVACAO = 7


def validar_nota(nota: float) -> bool:
    """
    Valida se a nota está dentro do intervalo permitido.
    
    Args:
        nota: Valor da nota a ser validada.
        
    Returns:
        True se a nota está válida, False caso contrário.
    """
    return NOTA_MINIMA <= nota <= NOTA_MAXIMA


def obter_nota(numero: int) -> float:
    """
    Obtém uma nota do usuário com tratamento de erros.
    
    Args:
        numero: Número da nota (1ª ou 2ª) para exibição na mensagem.
        
    Returns:
        A nota validada como float.
        
    Raises:
        ValueError: Se o usuário não digitar um número válido.
    """
    while True:
        try:
            nota = float(input(f'Digite a {numero}ª nota (0-10): '))
            
            if not validar_nota(nota):
                print(f'❌ Erro: A nota deve estar entre {NOTA_MINIMA} e {NOTA_MAXIMA}.')
                continue
                
            return nota
            
        except ValueError:
            print('❌ Erro: Digite um número válido.')


def calcular_media(nota1: float, nota2: float) -> float:
    """
    Calcula a média aritmética de duas notas.
    
    Args:
        nota1: Primeira nota.
        nota2: Segunda nota.
        
    Returns:
        A média das duas notas.
    """
    media = (nota1 + nota2) / 2
    return media


def exibir_resultado(nota1: float, nota2: float, media: float) -> None:
    """
    Exibe o resultado da média e o status de aprovação.
    
    Args:
        nota1: Primeira nota.
        nota2: Segunda nota.
        media: Média calculada.
    """
    print('\n' + '='*40)
    print(f'Primeira nota:  {nota1:.2f}')
    print(f'Segunda nota:   {nota2:.2f}')
    print(f'Média:          {media:.2f}')
    print('='*40)
    
    if media >= MEDIA_APROVACAO:
        print('✅ Resultado: APROVADO')
    else:
        print('❌ Resultado: REPROVADO')
    print('='*40 + '\n')


def main():
    """
    Função principal que coordena o fluxo do programa.
    """
    print('Calculadora de Média de Notas\n')
    
    try:
        # Obtém as notas com validação
        nota1 = obter_nota(1)
        nota2 = obter_nota(2)
        
        # Calcula a média
        media = calcular_media(nota1, nota2)
        
        # Exibe o resultado
        exibir_resultado(nota1, nota2, media)
        
    except KeyboardInterrupt:
        print('\n\n⚠️  Programa interrompido pelo usuário.')
    except Exception as e:
        print(f'\n❌ Erro inesperado: {e}')


if __name__ == '__main__':
    main()

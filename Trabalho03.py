# -- Definicao da árvore de Dialogo --

# Defini os nós (estados) através de dicionarios

# --- NPC REBECA ---
FINAL_BOM_RE = {
    'quem_fala': 'Rebeca', 
    'texto_npc': 'Eu amei te conhecer! Tenho que ir para aula agora e você também deveria, até mais! \nAmizade com Rebeca conquistada!',
    'humor_afetado': {'Rebeca': 20, 'Tiago': 0}, 
    'opcoes': []
}

FINAL_RUIM_RE = {
    'quem_fala': 'Rebeca', 
    'texto_npc': 'Que rude ... boa sorte calouro \nInimizade com Rebeca conquistada!',
    'humor_afetado': {'Rebeca': -20, 'Tiago': 0}, 
    'opcoes': []
}

FINAL_NEUTRO_RE = {
    'quem_fala': 'Rebeca', 
    'texto_npc': 'hmm ok, nem para dizer tchau...\nSuas escolhas terão consequencias...',
    'humor_afetado': {'Rebeca': -5, 'Tiago': 0}, 
    'opcoes': []
}

NO2_RE = {
    'quem_fala': 'Rebeca', 
    'texto_npc': 'Claro! É no laboratório 01! E fala que eu mandei um beijo pra professora Luciane!',
    'humor_afetado': {'Rebeca': 10, 'Tiago': 0},
    'opcoes': [
        ['AÇÃO: sair andando para a sala sem dizer nada', 'FINAL_NEUTRO_RE'], 
        ['Deixa comigo! Muito obrigado pela ajuda', 'FINAL_BOM_RE'] 
    ] 
}

NO1_RE = {
    'quem_fala': 'Rebeca', 
    'texto_npc': 'Oii! Muito bem-vindo! Sou a representante da turma, se quiser ajuda só chamar!',
    'humor_afetado': {'Rebeca': 5, 'Tiago': 0},
    'opcoes': [
        ['Não preciso da sua ajuda...', 'FINAL_RUIM_RE'], 
        ['Sim por favor! Preciso achar em que sala é a aula de AED!', 'NO2_RE']  
    ]
}


# --- NPC TIAGO ---
FINAL_BOM_TI = {
    'quem_fala': 'Tiago', 
    'texto_npc': 'Mandou bem calouro, espero ter ficando na tua turma em AED \nAmizade com Tiago conquistada!',
    'humor_afetado': {'Rebeca': 0, 'Tiago': 20}, 
    'opcoes': []
}

FINAL_RUIM_TI = {
    'quem_fala': 'Tiago', 
    'texto_npc': 'AÇÃO: revira os olhos e coloca os fones de novo \nInimizade com Tiago conquistada!',
    'humor_afetado': {'Rebeca': 0, 'Tiago': -30}, 
    'opcoes': []
}

FINAL_NEUTRO_TI = {
    'quem_fala': 'Tiago', 
    'texto_npc': 'Tanto faz novato.. \nSuas escolhas terão consequencias...',
    'humor_afetado': {'Rebeca': 0, 'Tiago': -15}, 
    'opcoes': []
}

NO2_TI = {
    'quem_fala': 'Tiago', 
    'texto_npc': 'Calma sério? É minha estrutura de dados favorita!',
    'humor_afetado': {'Rebeca': 0, 'Tiago': 20},
    'opcoes': [
        ['Eu acho a pior de todas', 'FINAL_NEUTRO_TI'], 
        ['Ótima escolha! Mas eu gosto muito da tabela hash', 'FINAL_BOM_TI'] 
    ] 
}

NO1_TI = {
    'quem_fala': 'Tiago', 
    'texto_npc': 'Eu te conheco?',
    'humor_afetado': {'Rebeca': 0, 'Tiago': 10},
    'opcoes': [
        ['Que rude... tchau', 'FINAL_RUIM_TI'], 
        ['Ainda não, mas amei tua camisa de árvore binária!', 'NO2_TI']  
    ]
}


NO_ESCOLHA = {
    'quem_fala': 'NARRADOR', 
    'texto_npc': 'Com quem você deseja falar?',
    'humor_afetado': {'Rebeca': 0, 'Tiago': 0}, 
    'opcoes': [
        ['Falar com Rebeca (Representante de Sala)', 'NO1_RE'], 
        ['Falar com Tiago (Garoto quieto com Fones)', 'NO1_TI'] 
    ]
}

# Dicionário principal para navegação (A Árvore Completa)
ARVORE_DIALOGO = {
    'NO_ESCOLHA': NO_ESCOLHA,
    # Nós do Ramo Rebeca
    'NO1_RE': NO1_RE, 'NO2_RE': NO2_RE, 'FINAL_BOM_RE': FINAL_BOM_RE, 'FINAL_RUIM_RE': FINAL_RUIM_RE, 'FINAL_NEUTRO_RE': FINAL_NEUTRO_RE,
    # Nós do Ramo Tiago
    'NO1_TI': NO1_TI, 'NO2_TI': NO2_TI, 'FINAL_BOM_TI': FINAL_BOM_TI, 'FINAL_RUIM_TI': FINAL_RUIM_TI, 'FINAL_NEUTRO_TI': FINAL_NEUTRO_TI
}

def iniciar_jogo():
    no_atual = "NO_ESCOLHA"
    status_npcs = {
        'Rebeca': 60,
        'Tiago': 40
    }
    print("\n" + "=" * 70)
    print("BEM-VINDO(A) A SUA NOVA FACULDADE")
    print("=" * 70)
    print("Há duas pessoa no corredor:")
    print("A sua direita uma garota alta com oculos e super arrumada segurnado uns livros, ela parece sorrir para todos que passa.")
    print("A sua esquerda tem um garoto meio baixo com um cabelo meio comprido usando um grande headset, ele parece estar procurando uma música para ouvir.\n")

    while ARVORE_DIALOGO[no_atual]['opcoes']:
        no_atual = ARVORE_DIALOGO[no_atual]

        for npc, mudanca in no_atual['humor_afetado'].items(): #items() extrai todos os valores do dicionário
            status_npcs[npc] += mudanca
            status_npcs[npc] = max(0, min(100, status_npcs[npc]))

        personagem_falando = no_atual['quem_fala']

        if personagem_falando != 'NARRADOR':
            humor_falante = status_npcs[personagem_falando]
            print(f"Humor {personagem_falando}: {humor_falante}/100")

        print(f"[{personagem_falando}]: {no_atual['texto_npc']}")

        opcoes = no_atual['opcoes']
        for i, (texto_opcao, _) in enumerate(opcoes): # Numera cada opcão atribui os indices para i e o texto para texto_opcao, o resto ignora
            print(f"[{i + 1}] {texto_opcao}")
        
        try:
            escolha = int(input("Escolha um número da opção: ")) - 1
            
            if 0 <= escolha < len(opcoes):
                # O novo nó atual é definido pela chave na lista de opções
                _, no_atual = opcoes[escolha]
            else:
                print("Escolha inválida. Tente novamente.")
                continue 
                
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue
        print("\n")

    
    no_final = ARVORE_DIALOGO[no_atual]
    for npc, mudanca in no_final['humor_afetado'].items():
        status_npcs[npc] += mudanca
        status_npcs[npc] = max(0, min(100, status_npcs[npc]))

    humor_final = status_npcs[personagem_falando]
    print(f"Humor {personagem_falando}: {humor_final}/100")
    print(f"[{no_final['quem_fala']}]: {no_final['texto_npc']}")
    
    print("=" * 70)
    print("FIM DO DIÁLOGO")
    print("=" * 70)


if __name__ == "__main__":
    iniciar_jogo()
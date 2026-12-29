# Mensagens dentro do PRINCE.EXE. Nunca passam do tamanho original. (endereco, ingles, portugues). Os textos que saem no DOS nao usam a~ nem o~ (a tela do DOS nao tem). A barra de baixo do jogo apaga qualquer letra com acento: la, so palavras sem acento
P = [(0x3aede, 'Abort', 'Sair'), (0x3aef0, 'Cancel ', 'Voltar '), (0x3af05, 'Retry', 'Reler'), (0x3af17, 'Disk error on drive %c:', 'Erro no disco %c:'),
(0x3af2f, 'Drive %c: not ready.\rPlease close the drive door.', 'Disco %c: não está pronto.\rVerifique o disquete.'),
(0x3af61, 'Drive %c: is write protected.\rPlease adjust the write protect tab.', 'O disco %c: está protegido.\rAjuste a trava do disquete.'),
(0x3afa4, 'Printer error.', 'Não imprimiu.'), (0x3afb3, 'Printer out of paper.', 'Impressora sem papel.'), (0x3afc9, 'System error.', 'Erro interno.'), (0x3affc, 'Invalid DOS path.', 'Caminho inválido.'),
(0x3b026, 'Yes', 'Sim'), (0x3b043, 'File already exists.\rReplace it?', 'O arquivo já existe.\rSubstituir?'), (0x3b07c, 'Drive ', 'Disco '), (0x3b0a5, 'Cancel ', 'Voltar '), (0x3b0ff, 'Drive ', 'Disco '), (0x3b128, 'Cancel ', 'Voltar '),
(0x3cfb6, 'Error in SaveShad(). Quit?', 'Erro em SaveShad(). Sair?'), (0x3cfd1, 'Error in LoadShad(). Quit?', 'Erro em LoadShad(). Sair?'), (0x3d1f8, 'Copy protection failure.', 'Símbolo errado.'),
(0x3d21c, 'Save Game', 'Salvar'), (0x3d226, 'Resume Game', 'Continuar'), (0x3d232, 'Quit Game', 'Sair'), (0x3d6a2, 'Error playing recorded game', 'Erro ao repetir a gravação'),
(0x3d7dc, '1 SECOND LEFT', 'FALTA 1 SEG.'), (0x3d7ea, '%d SECONDS LEFT', 'FALTAM %d SEG.'), (0x3d7fa, '%d MINUTES LEFT', 'FALTAM %d MIN.'), (0x3d80a, 'TIME HAS EXPIRED!', 'O TEMPO ACABOU!'),
(0x3d81c, 'PRESS BUTTON TO CONTINUE', 'APERTE PARA CONTINUAR'), (0x3d836, 'PRESS KEY TO CONTINUE', 'APERTE UMA TECLA'), (0x3d84c, 'Sound On', 'Com som'), (0x3d856, 'Sound Off', 'Sem som'),
(0x3d860, 'Ambient Music On', 'Com trilha'), (0x3d872, 'Ambient Music Off', 'Sem trilha'), (0x3d884, 'Music Unavailable', 'Sem trilha sonora'), (0x3d896, 'Joystick Unavailable', 'Sem joystick'),
(0x3d8ac, 'Joystick Mode', 'Joystick'), (0x3d8ba, 'Joystick Not Found', 'Sem joystick'), (0x3d8ce, 'Keyboard Mode', 'Teclado'), (0x3d8dc, 'GAME PAUSED', 'PAUSA'),
(0x3d8e8, 'Prince of Persia II only runs in MCGA video mode\n.The program is unable to detect an MCGA video mode.\n\n', 'Prince of Persia II precisa de placa de vídeo MCGA ou VGA.\nNenhuma foi encontrada.\n\n'),
(0x3d950, 'GAME SAVED', 'JOGO SALVO'), (0x3d95c, 'UNABLE TO SAVE GAME', 'ERRO AO SALVAR'),
(0x3d970, 'The digital sound card selected did not initialize.  There will be no digital sounds.', 'A placa de som digital escolhida falhou.  O jogo vai rodar sem vozes nem efeitos.'),
(0x3d9c6, 'The midi sound card selected did not initialize.  There will be no music.', 'A placa de música escolhida falhou.  O jogo vai rodar sem música.'),
(0x3da10, 'Insufficient far Memory', 'Falta memória (far)'), (0x3da28, 'System error.\r\rPress any key to return to DOS.', 'Erro interno.\r\rAperte uma tecla para sair.'),
(0x3da58, 'Couldn\'t find resource file "%s"', 'Falta o arquivo de dados "%s"'),
(0x3da7a, '\nCould not find the system configuration file %s.\nPlease run SETUP from within the Prince of Persia 2 directory.\n', '\nFalta o arquivo de configuraçäo %s.\nRode o SETUP dentro da pasta do Prince of Persia 2.\n'.replace('configuraçäo', 'ajustes')),
(0x3dafa, 'Insufficient near Memory.', 'Falta memória (near).'), (0x3e0fc, '\nThis machine needs to have %ld more bytes of base memory.\n\n', '\nFaltam %ld bytes de memória base para abrir o jogo.\n\n'), (0x3ebdb, 'Cancel', 'Voltar')]
TECLA = {0x3aede: 'S', 0x3b026: 'S'}   # tecla de atalho do botao (2 bytes antes do texto): Sair, Sim
FIXO = {0x3aef0, 0x3b07c, 0x3b0a5, 0x3b0ff, 0x3b128}   # seguidos de um simbolo: tamanho igual
def faz(G, O):
    b = bytearray(open(G + 'PRINCE.EXE', 'rb').read())
    for a, en, pt in P:
        e, p = en.encode('cp850'), pt.encode('cp850'); assert b[a:a + len(e)] == e, hex(a); assert len(p) <= len(e), (pt, len(p), len(e))
        assert en.count('%') == pt.count('%') and (a in FIXO) == (b[a + len(e)] != 0), hex(a)
        if a in FIXO: assert len(p) == len(e)
        b[a:a + len(e)] = p + b'\0' * (len(e) - len(p))
    for a, t in TECLA.items(): assert b[a - 1] == 0 and b[a - 2] in b'AY', b[a - 2:a]; b[a - 2] = ord(t)
    open(O + 'PRINCE.EXE', 'wb').write(b); print('PRINCE.EXE', len(P), 'textos')

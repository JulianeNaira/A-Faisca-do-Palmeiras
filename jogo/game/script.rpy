# A FAÍSCA DO PALMEIRAS — Roteiro completo em Ren’Py (15 atos)
# Adaptação educativa baseada no roteiro da equipe e na dissertação de Joana Yglesias e Silva (UFRJ, 2026).
# Os diálogos dos personagens ficcionais são dramatizações, NÃO transcrições documentais.
# Siga o GUIA_DE_INSTALACAO_E_REVISAO.txt para os nomes dos arquivos de imagens.
# Revisão: diálogos e menus; nenhuma imagem nova exigida.
# Este arquivo substitui TODO o conteúdo anterior de game/script.rpy (faça cópia antes).
# Não copie este script para screens.rpy.

# Nomes dos personagens maiores, em negrito e com contorno para legibilidade.
# Se o projeto usa uma screen say personalizada, confirme que ela utiliza who_style.
# Declaração de personagens — sem duplicações de labels ou nomes de imagem.
define tiago = Character("Tiago", color="#62b9ff", who_bold=True, who_size=48, who_outlines=[(2, "#111721", 0, 0)])
define maria = Character("Dona Maria", color="#ff9b8a", who_bold=True, who_size=48, who_outlines=[(2, "#111721", 0, 0)])
define rita = Character("Dona Rita", color="#73df9e", who_bold=True, who_size=48, who_outlines=[(2, "#111721", 0, 0)])
define francisca = Character("Vovó Francisca", color="#d8a5ff", who_bold=True, who_size=48, who_outlines=[(2, "#111721", 0, 0)])
define joao = Character("Seu João", color="#e5c18e", who_bold=True, who_size=48, who_outlines=[(2, "#111721", 0, 0)])
define joaquim = Character("Joaquim Melo", color="#ffda7d", who_bold=True, who_size=48, who_outlines=[(2, "#111721", 0, 0)])
define morador = Character("Morador", color="#b2d4ff", who_bold=True, who_size=48, who_outlines=[(2, "#111721", 0, 0)])
define comerciante = Character("Seu Zé", color="#ffa9a9", who_bold=True, who_size=48, who_outlines=[(2, "#111721", 0, 0)])
define programador = Character("Jovem Programador", color="#b8adff", who_bold=True, who_size=48, who_outlines=[(2, "#111721", 0, 0)])
define especialista = Character("Especialista", color="#aee3ff", who_bold=True, who_size=48, who_outlines=[(2, "#111721", 0, 0)])
define lideranca = Character("Liderança Local", color="#ffc88a", who_bold=True, who_size=48, who_outlines=[(2, "#111721", 0, 0)])
define operador = Character("Operador da Usina", color="#a6e8cd", who_bold=True, who_size=48, who_outlines=[(2, "#111721", 0, 0)])
define narrador = Character(None, what_italic=True)

# Imagens: o jogo procura tanto em game/images/ quanto na raiz de game/.
# Se uma imagem ainda não foi salva, aparece um fundo provisório e o jogo CONTINUA.
# A configuração 1920x1080 cobre a tela e preserva a proporção com um recorte mínimo.
init -1 python:
    def fundo_do_jogo(arquivo, nome):
        candidatos = ["images/" + arquivo, arquivo]
        # Aceita também a nomenclatura simplificada cenaNN.jpg.
        simplificado = nome + ".jpg"
        candidatos.extend(["images/" + simplificado, simplificado])
        for caminho in candidatos:
            if renpy.loadable(caminho):
                return Transform(caminho, fit="cover", xysize=(1920, 1080))
        return Fixed(
            Solid("#142431"),
            Text("IMAGEM PENDENTE: " + nome, size=46, color="#FFFFFF", xalign=0.5, yalign=0.5),
            xysize=(1920, 1080)
        )

image cena4p1 = fundo_do_jogo("cena4p1_recriada.jpg", "cena4p1")
image cena4p2 = fundo_do_jogo("cena4p2_recriada.jpg", "cena4p2")
image cena4p3 = fundo_do_jogo("cena4p3_recriada.jpg", "cena4p3")
image cena1 = fundo_do_jogo("cena1_recriada.jpg", "cena1")
image cena2 = fundo_do_jogo("cena2_recriada.jpg", "cena2")
image cena3 = fundo_do_jogo("cena3_recriada.jpg", "cena3")
image cena4 = fundo_do_jogo("cena4.jpg", "cena4")
image cena5 = fundo_do_jogo("cena5.jpg", "cena5")
image cena6 = fundo_do_jogo("cena6_1920x1080.jpg", "cena6")
image cena7 = fundo_do_jogo("cena7.jpg", "cena7")
image cena8 = fundo_do_jogo("cena8_1920x1080.jpg", "cena8")
image cena9 = fundo_do_jogo("cena9_dona_rita_irritada_tiago_assustado.jpg", "cena9")
image cena10 = fundo_do_jogo("cena10_1920x1080.jpg", "cena10")
image cena11 = fundo_do_jogo("cena11_1920x1080.jpg", "cena11")
image cena12 = fundo_do_jogo("cena12.jpg", "cena12")
image cena13 = fundo_do_jogo("cena13.jpg", "cena13")
image cena14 = fundo_do_jogo("cena14_tiago_pergunta.jpg", "cena14")
image cena15 = fundo_do_jogo("cena15_vo_francisca_cinco_dedos.jpg", "cena15")
image cena16 = fundo_do_jogo("cena16_tiago_vo_francisca.jpg", "cena16")
image cena17 = fundo_do_jogo("cena17_vo_francisca_concordando.jpg", "cena17")
image cena18 = fundo_do_jogo("cena18.jpg", "cena18")
image cena19 = fundo_do_jogo("cena19.jpg", "cena19")
image cena20 = fundo_do_jogo("cena20.jpg", "cena20")
image cena21 = fundo_do_jogo("cena21.jpg", "cena21")
image cena22 = fundo_do_jogo("cena22.jpg", "cena22")
image cena23 = fundo_do_jogo("cena23.jpg", "cena23")
image cena24 = fundo_do_jogo("cena24.jpg", "cena24")
image cena25 = fundo_do_jogo("cena25.jpg", "cena25")
image cena26 = fundo_do_jogo("cena26.jpg", "cena26")
image cena27 = fundo_do_jogo("Cena_27_Tiago_Seu_Joao.jpg", "cena27")
image cena28 = fundo_do_jogo("Cena_28_Seu_Joao_Explica_Gestao.jpg", "cena28")
image cena29 = fundo_do_jogo("Cena_29_Tiago_Examina_Planta.jpg", "cena29")
image cena30 = fundo_do_jogo("Cena_30_Seu_Joao_Questiona_Tiago.jpg", "cena30")
image cena31 = fundo_do_jogo("Cena_31_Seu_Joao_Reprova_Proposta.jpg", "cena31")
image cena32 = fundo_do_jogo("Cena_32_Tiago_Reconhece_Erro.jpg", "cena32")
image cena33 = fundo_do_jogo("Cena_33_Seu_Joao_Explica_Participacao_Popular.jpg", "cena33")
image cena34 = fundo_do_jogo("Cena_34_Tiago_Demonstra_Admiracao.jpg", "cena34")
image cena35 = fundo_do_jogo("Cena_35_Seu_Joao_Indica_ASMOCONP.jpg", "cena35")
image cena36 = fundo_do_jogo("Cena_36_Tiago_Se_Despede.jpg", "cena36")
# Quatro imagens adicionais para o encontro na ASMOCONP, ANTES da cena 37.
# Sem texto embutido ou balões; falas aparecem somente na interface Ren'Py.
image cena36a = fundo_do_jogo("cena36a.jpg", "cena36a")
image cena36b = fundo_do_jogo("cena36b.jpg", "cena36b")
image cena36c = fundo_do_jogo("cena36c.jpg", "cena36c")
image cena36d = fundo_do_jogo("cena36d.jpg", "cena36d")
# Estas imagens de ligação são OPCIONAIS. Se não existirem, mostramos imagens já prontas.
image cena57a = fundo_do_jogo("cena57a.jpg", "cena57a")
image cena62a = fundo_do_jogo("cena62a.jpg", "cena62a")
image cena67a = fundo_do_jogo("cena67a.jpg", "cena67a")
image cena72a = fundo_do_jogo("cena72a.jpg", "cena72a")
image cena83a = fundo_do_jogo("cena83a.jpg", "cena83a")
image cena37 = fundo_do_jogo("Cena_37_Assembleia_Tiago_Roupa_Nova.jpg", "cena37")
image cena38 = fundo_do_jogo("Cena_38_Tiago_Questiona_Joaquim.jpg", "cena38")
image cena39 = fundo_do_jogo("Cena_39_Morador_Explica_Custos_Urbanizacao.jpg", "cena39")
image cena40 = fundo_do_jogo("Cena_40_Joaquim_Explica_Consequencia.jpg", "cena40")
image cena41 = fundo_do_jogo("Cena_41_Assembleia_Aprova_Solucao_Comunitaria.jpg", "cena41")
image cena42 = fundo_do_jogo("Cena_42_Por_Que_Somos_Pobres.jpg", "cena42")
image cena43 = fundo_do_jogo("Cena_43_Tiago_Compreende_Saida_Dinheiro.jpg", "cena43")
image cena44 = fundo_do_jogo("Cena_44_Joaquim_Explica_Dificuldade_Credito.jpg", "cena44")
image cena45 = fundo_do_jogo("Cena_45_Joaquim_Explica_Financiamento_Local.jpg", "cena45")
image cena46 = fundo_do_jogo("Cena_46_Joaquim_Propoe_Banco_Comunitario.jpg", "cena46")
image cena47 = fundo_do_jogo("Cena_47_Inauguracao_Banco_Palmas_1998.jpg", "cena47")
image cena48 = fundo_do_jogo("Cena_48_Dona_Francisca_Banco_Palmas.jpg", "cena48")
image cena49 = fundo_do_jogo("Cena_49_Joaquim_Conta_Origem_PalmaCard.jpg", "cena49")
image cena50 = fundo_do_jogo("Cena_50_Tiago_Compreende_PalmaCard.jpg", "cena50")
image cena51 = fundo_do_jogo("Cena_51_Joaquim_Defende_PalmaCard.jpg", "cena51")
image cena52 = fundo_do_jogo("Cena_52_Joaquim_Explica_PalmaCard.jpg", "cena52")
image cena53 = fundo_do_jogo("Cena_53_Mercearia_Seu_Ze.jpg", "cena53")
image cena54 = fundo_do_jogo("Cena_54_Tiago_Explica_Confianca_Local.jpg", "cena54")
image cena55 = fundo_do_jogo("Cena_55_Seu_Ze_Pergunta_Moeda_Palma.jpg", "cena55")
image cena56 = fundo_do_jogo("Cena_56_Morador_Explica_Moeda_Palma.jpg", "cena56")
image cena57 = fundo_do_jogo("Cena_57_Seu_Ze_Aperta_Mao_Tiago.jpg", "cena57")
image cena58 = fundo_do_jogo("Cena_58_PalmasLab_E_dinheiro.jpg", "cena58")
image cena59 = fundo_do_jogo("Cena_59_Tiago_Questiona_Banco_Digital.jpg", "cena59")
image cena60 = fundo_do_jogo("Cena_60_Joaquim_Tecnologia_Social.jpg", "cena60")
image cena61 = fundo_do_jogo("Cena_61_Programador_Explica_Tecnologia_Social.jpg", "cena61")
image cena62 = fundo_do_jogo("Cena_62_Expansao_E_dinheiro.jpg", "cena62")
image cena63 = fundo_do_jogo("Cena_63_Conta_de_Luz_Verso.jpg", "cena63")
image cena64 = fundo_do_jogo("Cena_64_Dona_Maria_Energia_Solar.jpg", "cena64")
image cena65 = fundo_do_jogo("Cena_65_Tiago_Questiona_Energia_Cara.jpg", "cena65")
image cena66 = fundo_do_jogo("Cena_66_Dona_Maria_Explica_Energia_Solar.jpg", "cena66")
image cena67 = fundo_do_jogo("Cena_67_Tiago_Dona_Maria_PalmaSolar.jpg", "cena67")
image cena68 = fundo_do_jogo("Cena_68_Tiago_Leis_Energia.jpg", "cena68")
image cena69 = fundo_do_jogo("Cena_69_Especialista_Explica_Leis_Energia.jpg", "cena69")
image cena70 = fundo_do_jogo("Cena_70_Lideranca_Pergunta_Geracao_Compartilhada.jpg", "cena70")
image cena71 = fundo_do_jogo("Cena_71_Especialista_Explica_Geracao_Compartilhada.jpg", "cena71")
image cena72 = fundo_do_jogo("Cena_72_PalmaSolar_Geracao_Compartilhada.jpg", "cena72")
image cena73 = fundo_do_jogo("Cena_73_Morador_Custo_Painel_Solar.jpg", "cena73")
image cena74 = fundo_do_jogo("Cena_74_Tiago_Explica_Solucao_Comunitaria.jpg", "cena74")
image cena75 = fundo_do_jogo("Cena_75_Tiago_Arrependido.jpg", "cena75")
image cena76 = fundo_do_jogo("Cena_76_PalmaSolar_Sem_Inauguracao.jpg", "cena76")
# A cena 77 antiga mostra Tiago inaugurando a usina, o que é historicamente incorreto.
# Substitua por cena77_sem_tiago.jpg: evento de 2025 apenas com moradores.
# Sem esse novo arquivo, o roteiro usa uma transição escrita, sem mostrar uma imagem errada.
image cena77 = fundo_do_jogo("cena77_sem_tiago.jpg", "cena77")
image cena78 = fundo_do_jogo("cena78.jpg", "cena78")
image cena79 = fundo_do_jogo("cena79.jpg", "cena79")
image cena80 = fundo_do_jogo("cena80.jpg", "cena80")
image cena81 = fundo_do_jogo("cena81.jpg", "cena81")
image cena82 = fundo_do_jogo("cena82.jpg", "cena82")
image cena83 = fundo_do_jogo("cena83.jpg", "cena83")
image cena84 = fundo_do_jogo("cena84.jpg", "cena84")
image cena85 = fundo_do_jogo("cena85.jpg", "cena85")
image cena86 = fundo_do_jogo("cena86.jpg", "cena86")
image cena87 = fundo_do_jogo("cena87.jpg", "cena87")
image cena88 = fundo_do_jogo("cena88.jpg", "cena88")
image cena89 = fundo_do_jogo("cena89.jpg", "cena89")


# Cenas adicionais: nomes existentes preservados; fundos provisórios se faltarem arquivos.
image cena35a = fundo_do_jogo("cena35a.jpg", "cena35a")
image cena35b = fundo_do_jogo("cena35b.jpg", "cena35b")
image cena35c = fundo_do_jogo("cena35c.jpg", "cena35c")
image cena35d = fundo_do_jogo("cena35d.jpg", "cena35d")
image cena35e = fundo_do_jogo("cena35e.jpg", "cena35e")
image cena35f = fundo_do_jogo("cena35f.jpg", "cena35f")
image cena35g = fundo_do_jogo("cena35g.jpg", "cena35g")
image cena35h = fundo_do_jogo("cena35h.jpg", "cena35h")
image cena35i = fundo_do_jogo("cena35i.jpg", "cena35i")
image cena35j = fundo_do_jogo("cena35j.jpg", "cena35j")
image cena35k = fundo_do_jogo("cena35k.jpg", "cena35k")
image cena35l = fundo_do_jogo("cena35l.jpg", "cena35l")
image cena35m = fundo_do_jogo("cena35m.jpg", "cena35m")
image cena35n = fundo_do_jogo("cena35n.jpg", "cena35n")
image cena35o = fundo_do_jogo("cena35o.jpg", "cena35o")
image cena35p = fundo_do_jogo("cena35p.jpg", "cena35p")
image cena35q = fundo_do_jogo("cena35q.jpg", "cena35q")
image cena35r = fundo_do_jogo("cena35r.jpg", "cena35r")
image cena35s = fundo_do_jogo("cena35s.jpg", "cena35s")
image cena35t = fundo_do_jogo("cena35t.jpg", "cena35t")
image cena35u = fundo_do_jogo("cena35u.jpg", "cena35u")
image cena35v = fundo_do_jogo("cena35v.jpg", "cena35v")
image cena35w = fundo_do_jogo("cena35w.jpg", "cena35w")
image cena35x = fundo_do_jogo("cena35x.jpg", "cena35x")
image cena35y = fundo_do_jogo("cena35y.jpg", "cena35y")
image cena36e = fundo_do_jogo("cena36e.jpg", "cena36e")
image cena36f = fundo_do_jogo("cena36f.jpg", "cena36f")
image cena36g = fundo_do_jogo("cena36g.jpg", "cena36g")
image cena36h = fundo_do_jogo("cena36h.jpg", "cena36h")
image cena36i = fundo_do_jogo("cena36i.jpg", "cena36i")
image cena36j = fundo_do_jogo("cena36j.jpg", "cena36j")
image cena36k = fundo_do_jogo("cena36k.jpg", "cena36k")
image cena36l = fundo_do_jogo("cena36l.jpg", "cena36l")
image cena36m = fundo_do_jogo("cena36m.jpg", "cena36m")
image cena36n = fundo_do_jogo("cena36n.jpg", "cena36n")
image cena55a = fundo_do_jogo("cena55a.jpg", "cena55a")
image cena57b = fundo_do_jogo("cena57b.jpg", "cena57b")
image cena57c = fundo_do_jogo("cena57c.jpg", "cena57c")
image cena57d = fundo_do_jogo("cena57d.jpg", "cena57d")
image cena57e = fundo_do_jogo("cena57e.jpg", "cena57e")
image cena58a = fundo_do_jogo("cena58a.jpg", "cena58a")
image cena58b = fundo_do_jogo("cena58b.jpg", "cena58b")
image cena59a = fundo_do_jogo("cena59a.jpg", "cena59a")
image cena59b = fundo_do_jogo("cena59b.jpg", "cena59b")
image cena62c = fundo_do_jogo("cena62c.jpg", "cena62c")
image cena62d = fundo_do_jogo("cena62d.jpg", "cena62d")
image cena62e = fundo_do_jogo("cena62e.jpg", "cena62e")
image cena62f = fundo_do_jogo("cena62f.jpg", "cena62f")
image cena62g = fundo_do_jogo("cena62g.jpg", "cena62g")
image cena64a = fundo_do_jogo("cena64a.jpg", "cena64a")
image cena64b = fundo_do_jogo("cena64b.jpg", "cena64b")
image cena65a = fundo_do_jogo("cena65a.jpg", "cena65a")
image cena67b = fundo_do_jogo("cena67b.jpg", "cena67b")
image cena67c = fundo_do_jogo("cena67c.jpg", "cena67c")
image cena69a = fundo_do_jogo("cena69a.jpg", "cena69a")
image cena69b = fundo_do_jogo("cena69b.jpg", "cena69b")
image cena70a = fundo_do_jogo("cena70a.jpg", "cena70a")
image cena72b = fundo_do_jogo("cena72b.jpg", "cena72b")
image cena72c = fundo_do_jogo("cena72c.jpg", "cena72c")
image cena72d = fundo_do_jogo("cena72d.jpg", "cena72d")
image cena72e = fundo_do_jogo("cena72e.jpg", "cena72e")
image cena73a = fundo_do_jogo("cena73a.jpg", "cena73a")
image cena73b = fundo_do_jogo("cena73b.jpg", "cena73b")
image cena74a = fundo_do_jogo("cena74a.jpg", "cena74a")
image cena75a = fundo_do_jogo("cena75a.jpg", "cena75a")
image cena76a = fundo_do_jogo("cena76a.jpg", "cena76a")
image cena76b = fundo_do_jogo("cena76b.jpg", "cena76b")
image cena77a = fundo_do_jogo("cena77a.jpg", "cena77a")
image cena77b = fundo_do_jogo("cena77b.jpg", "cena77b")
image cena77c = fundo_do_jogo("cena77c.jpg", "cena77c")
image cena78a = fundo_do_jogo("cena78a.jpg", "cena78a")
image cena78b = fundo_do_jogo("cena78b.jpg", "cena78b")
image cena78c = fundo_do_jogo("cena78c.jpg", "cena78c")
image cena80a = fundo_do_jogo("cena80a.jpg", "cena80a")
image cena83b = fundo_do_jogo("cena83b.jpg", "cena83b")
image cena83c = fundo_do_jogo("cena83c.jpg", "cena83c")
image cena83d = fundo_do_jogo("cena83d.jpg", "cena83d")
image cena84a = fundo_do_jogo("cena84a.jpg", "cena84a")
image cena84b = fundo_do_jogo("cena84b.jpg", "cena84b")
image cena84c = fundo_do_jogo("cena84c.jpg", "cena84c")
image cena84d = fundo_do_jogo("cena84d.jpg", "cena84d")
image cena85a = fundo_do_jogo("cena85a.jpg", "cena85a")
image cena85b = fundo_do_jogo("cena85b.jpg", "cena85b")
image cena86a = fundo_do_jogo("cena86a.jpg", "cena86a")
image cena87a = fundo_do_jogo("cena87a.jpg", "cena87a")
image cena88a = fundo_do_jogo("cena88a.jpg", "cena88a")

# Fotos reais opcionais do epílogo: devem ser fotografias autênticas, não imagens geradas.
image foto_real_palmasolar = fundo_do_jogo("foto_real_palmasolar.jpg", "foto_real_palmasolar")
image foto_real_banco_palmas = fundo_do_jogo("foto_real_banco_palmas.jpg", "foto_real_banco_palmas")
image foto_real_natal = fundo_do_jogo("foto_real_natal.jpg", "foto_real_natal")

# Auxiliar: as decisões incorretas retornam para a mesma pergunta.
# Os cards "SABER MAIS" são exibidos como texto normal, sem exigir arquivos extras.
# Nos Atos 8 e 9, as cenas da costureira e da mercearia ilustram a narrativa de Joaquim.
# As falas e nomes aparecem SOMENTE na interface, nunca embutidos nas imagens.
# Linha do tempo: o presente narrativo é 2026, DEPOIS da inauguração da PalmaSolar (2025).
# Acontecimentos entre os anos 1970 e 2025 surgem em relatos, memórias e cenas imaginadas.
# Tiago é um personagem-guia FICCIONAL: sua presença em cenas antigas não é histórica.
# As escolhas servem à aprendizagem e NÃO modificam acontecimentos reais.
# A PalmaSolar foi inaugurada em 2025. Tiago NÃO a criou nem altera sua fundação;
# sua investigação em 2026 busca solucionar a conta de luz de sua própria família.

label start:
    # ATO 1 — A CONTA NA MESA
    scene black with fade
    centered "{color=#FFFFFF}{size=64}{b}CONJUNTO PALMEIRAS{/b}{/size}\n{size=34}2026{/size}{/color}"
    scene cena1 with fade
    maria "Tiago, meu filho... vem cá. Olha essa conta de luz que chegou hoje. Subiu quase o dobro do mês passado!"
    scene cena2 with dissolve
    tiago "Mãe, mas a gente mal liga o ventilador durante o dia! Como veio tão cara?"
    scene cena3 with dissolve
    maria "Não sei, filho. Se a gente pagar esse valor todo, vou ter que cortar a mistura da semana e segurar no gás de cozinha. O que a gente faz?"
    jump escolha_ato1

label escolha_ato1:
    menu:
        "Mãe, vamos reduzir o uso dos aparelhos, inclusive desligar a geladeira à noite, antes de investigar a conta.":
            jump ato1_opcao_a
        "Mãe, não corta a comida. Vamos entender a conta e conversar com os vizinhos.":
            jump ato1_opcao_b
label ato1_opcao_a:
    scene cena4p1 with dissolve
    maria "Menino, tu tá doido? Desligar a geladeira pode estragar nossa comida. No fim, o prejuízo pode ser ainda maior!"
    scene cena4p3 with dissolve
    tiago "Você tem razão. Não adianta comprometer nossa alimentação. Precisamos entender o valor da tarifa e nossos direitos."
    narrador "{i}SABER MAIS: Pobreza energética não é só falta de ligação elétrica. Também é não conseguir pagar pela energia necessária sem sacrificar alimentação, saúde e conforto.{/i}"
    jump escolha_ato1
label ato1_opcao_b:
    scene cena4p2 with dissolve
    maria "Tem razão, meu filho. Conversa com o pessoal do bairro, vê se na casa dos vizinhos também tá assim."
    narrador "{i}SABER MAIS: A dissertação cita consumo per capita de cerca de 370 kWh por ano para a classe de renda mais baixa, bem inferior ao das classes altas (dados de 2019 apresentados pela EPE).{/i}"
    jump ato_02

label ato_02:
    # ATO 2 — POBREZA ENERGÉTICA NÃO É SÓ ESCURIDÃO
    scene cena5 with fade
    tiago "Dona Rita, a senhora conseguiu pagar a conta de luz esse mês?"
    scene cena6 with dissolve
    rita "Ô, Tiago... tive que escolher: ou pagava a luz para não cortarem, ou comprava remédios e carne. Escolhi a conta. Ter o fio ligado não quer dizer que dá pra pagar!"
    scene cena7 with dissolve
    tiago "Isso não tá certo. Tanta gente aqui no bairro passa por essa mesma situação?"
    scene cena8 with dissolve
    rita "Passa, Tiago. Tem gente que mantém a luz, mas deixa de comprar comida porque o dinheiro foi todo para a conta."
    jump escolha_ato2
label escolha_ato2:
    menu:
        "A senhora tem razão: energia precisa caber no orçamento sem tirar a comida da mesa.":
            jump ato2_opcao_b

        "Será que aumentar a renda com mais horas de trabalho seria suficiente para resolver esse problema?":
            jump ato2_opcao_a
label ato2_opcao_a:
    scene cena9 with dissolve
    rita "Meu filho, já trabalho o dia inteiro! Não é só falta de esforço. A tarifa pesa demais, especialmente para quem ganha pouco."
    narrador "{i}SABER MAIS: A dissertação apresenta pesquisa IPEC/Instituto Pólis: cerca de 36%% das famílias comprometem quase metade da renda com eletricidade e combustíveis de cozinha; 22%% relataram reduzir alimentos para pagar luz.{/i}"
    jump escolha_ato2
label ato2_opcao_b:
    scene cena10 with dissolve
    rita "Exatamente, Tiago. Isso é parte da pobreza energética que muita gente não enxerga."
    scene cena11 with dissolve
    tiago "Preciso conversar com minha avó. Ela conhece a história do bairro e como o povo lutou para melhorar a vida aqui. Tchau, Dona Rita!"
    jump ato_03

label ato_03:
    # ATO 3 — A MEMÓRIA DA REMOÇÃO
    # A conversa com a avó acontece no presente narrativo (2026): as imagens antigas são memórias narradas.
    scene cena12 with fade
    tiago "Vó, a senhora tava me mostrando aquela foto antiga do Mucuripe. Como era a vida do pessoal antes de chegar aqui?"
    scene cena13 with dissolve
    francisca "Olha essa foto, Tiago. Muita gente vivia da pesca e tinha laços com o mar, com o trabalho e com os vizinhos."
    scene cena14 with dissolve
    tiago "E por que vocês vieram morar aqui no Conjunto Palmeiras, vó?"
    scene cena15 with dissolve
    francisca "Durante a ditadura, famílias foram removidas da orla e levadas em caçambas para uma área alagadiça, sem água, luz e ruas adequadas. A gente perdeu muita coisa, mas não perdeu a coragem."
    jump escolha_ato3
label escolha_ato3:
    menu:
        "A mudança foi acompanhada da entrega de casas prontas e infraestrutura pela Prefeitura?":
            jump ato3_opcao_a
        "Isso foi uma violência contra a história e o trabalho de vocês!":
            jump ato3_opcao_b
label ato3_opcao_a:
    scene cena16 with dissolve
    francisca "Casas prontas, não. As famílias receberam lotes e algum material para levantar um cômodo. Havia prazo de trinta dias, e muitos começaram em condições duríssimas."
    jump escolha_ato3
label ato3_opcao_b:
    scene cena17 with dissolve
    francisca "Foi sim, meu neto. Tivemos que reconstruir nosso lugar, mesmo sem chão firme para pisar."
    narrador "{i}SABER MAIS: A formação do Conjunto Palmeiras envolve deslocamento forçado, exclusão urbana e a reconstrução coletiva de um território e de sua identidade.{/i}"
    jump ato_04

label ato_04:
    # ATO 4 — O ULTIMATO DA ADUTORA (1988)
    # A avó relata os fatos de 1988 ao Tiago do presente.
    scene cena18 with fade
    tiago "Vó, e como vocês enfrentaram as enchentes e a falta de saneamento no bairro?"
    scene cena19 with dissolve
    francisca "Toda época de chuva era uma tragédia. A água invadia as casas e a gente perdia o pouco que tinha. Pedimos drenagem durante anos, sem resposta suficiente."
    scene cena20 with dissolve
    tiago "E como conseguiram que a obra do canal saísse?"
    scene cena21 with dissolve
    francisca "Em 1988, os moradores deram um ultimato: se a obra não começasse em quinze dias, ameaçariam explodir a adutora que atravessava o bairro!"
    jump escolha_ato4
label escolha_ato4:
    menu:
        "Foi a organização comunitária que fez o governo ouvir vocês!":
            jump ato4_opcao_b

        "O resultado dependeu principalmente da capacidade de executar a ameaça?":
            jump ato4_opcao_a
label ato4_opcao_a:
    scene cena22 with dissolve
    francisca "Não tínhamos meios para cumprir a ameaça. O que fez diferença foi a mobilização do povo e a negociação, até o compromisso de iniciar a obra."
    jump escolha_ato4
label ato4_opcao_b:
    scene cena23 with dissolve
    francisca "Isso mesmo. A conquista mostrou que obras públicas também dependem de disputa, participação e decisões coletivas."
    narrador "{i}SABER MAIS: Pela perspectiva Ciência, Tecnologia e Sociedade, o canal é um acontecimento sociotécnico: engenharia e organização popular caminham juntas.{/i}"
    scene cena24 with dissolve
    tiago "Vó, depois que vocês conseguiram o compromisso da obra, como foi construir tudo aquilo nos anos seguintes?"
    scene cena25 with dissolve
    francisca "A Associação ajudou a gerir a obra do PRORENDA. Procura o Seu João, que participou dessas decisões e pode te explicar."
    scene cena26 with dissolve
    tiago "Vou conversar com ele! Obrigado por contar essa história, vó."
    jump ato_05

label ato_05:
    # ATO 5 — O CANAL DE DRENAGEM E A CIDADANIA
    scene black with fade
    narrador "No dia seguinte, Tiago procura Seu João para entender como a comunidade participou da construção do canal, realizada nos anos 1990."
    scene cena27 with fade
    tiago "Bom dia, Seu João! Minha avó me contou sobre a luta pelo canal. Como a Associação participou da obra?"
    scene cena28 with dissolve
    joao "Bom dia, Tiago! Por meio do PRORENDA, os recursos eram repassados à Associação. Com assessoria técnica e prestação de contas, o bairro acompanhava os gastos, as decisões e a execução."
    joao "Os moradores não participaram apenas das reivindicações. Também ajudaram a decidir como a obra seria realizada."
    scene cena29 with dissolve
    tiago "Olhando a planta, parece que o traçado do canal atingiria a casa de algumas famílias!"
    scene cena30 with dissolve
    joao "Pois é. Precisávamos enfrentar as enchentes sem criar outro problema para os moradores. Imagine que você estivesse participando dessas decisões. O que sugeriria?"
    jump escolha_ato5

label escolha_ato5:
    menu:
        "Conversar com as famílias, estudar ajustes no traçado e buscar alternativas de moradia no próprio bairro.":
            jump ato5_opcao_b

        "Manter o traçado original para facilitar a execução e indenizar as famílias atingidas.":
            jump ato5_opcao_a

label ato5_opcao_a:
    scene cena31 with dissolve
    joao "Isso poderia parecer mais rápido. Mas uma indenização, por si só, não garante que as famílias continuem perto do trabalho, dos parentes e dos vizinhos."
    joao "Lembra da história que sua avó contou sobre as remoções? Uma obra para melhorar o bairro não deveria repetir aquela exclusão."
    scene cena32 with dissolve
    tiago "O senhor tem razão. Resolver o problema da água não pode criar outro problema para os moradores."
    jump escolha_ato5

label ato5_opcao_b:
    scene cena33 with dissolve
    joao "Foram necessárias visitas, acordos e ajustes no projeto. O conhecimento dos técnicos era importante, mas os moradores também conheciam o território e suas necessidades."
    joao "Isso também é fazer engenharia: ouvir quem vai viver com a obra."
    scene cena34 with dissolve
    tiago "Incrível! A comunidade não ficou só esperando: participou das decisões técnicas e da execução."
    narrador "{i}SABER MAIS: Uma solução tecnológica envolve conhecimentos técnicos, decisões sociais e políticas e os conhecimentos da própria comunidade.{/i}"
    scene cena35 with dissolve
    joao "Mas a história não acabou com a construção do canal, Tiago. Depois que conseguimos melhorar o bairro, descobrimos que ainda faltava resolver um problema muito importante."
    scene cena35a with dissolve
    tiago "Outro problema, Seu João? Mas eu pensei que, com as ruas e a drenagem, a vida dos moradores tivesse melhorado bastante!"
    jump ato_06

label ato_06:
    # ATO 6 — BAIRRO URBANIZADO, POVO POBRE
    # Conversa entre Tiago e Seu João no presente.
    scene cena35b with dissolve
    joao "Melhorou, sim! O canal ajudou a enfrentar as enchentes, e o bairro conquistou infraestrutura. Mas melhorar as ruas não significava que as famílias tinham dinheiro para viver aqui."

    scene cena35c with dissolve
    tiago "Como assim, Seu João? As melhorias não deveriam facilitar a vida de todo mundo?"

    scene cena35d with dissolve
    joao "Deveriam, mas junto com a urbanização vieram novas despesas: água, luz, esgoto e impostos. Muitas famílias continuavam desempregadas ou ganhando muito pouco."

    joao "Em 1997, a comunidade se reuniu para discutir esse problema. Precisávamos descobrir como melhorar não apenas as ruas, mas também a renda dos moradores."

    scene cena35e with dissolve
    tiago "Então o bairro estava melhorando por fora, mas muita gente ainda não tinha condições de pagar para continuar morando nele?"

    scene cena35f with dissolve
    joao "Exatamente! Foi aí que percebemos que a luta por infraestrutura precisava continuar como uma luta por trabalho e renda."
    scene cena35g with dissolve
    joao "Depois de tudo que te contei, Tiago, o que você acha que aprendemos com essa situação?"

    jump escolha_ato6

label escolha_ato6:
    # Tiago responde a uma pergunta sobre o passado.
    # A escolha NÃO modifica a história.

   
    menu:
        "A urbanização, por si só, seria suficiente para melhorar a renda das famílias.":
            jump ato6_opcao_a

        "A urbanização era importante, mas também precisávamos gerar trabalho e renda.":
            jump ato6_opcao_b

label ato6_opcao_a:
    scene cena35h with dissolve
    joao "Não é bem assim, Tiago. A infraestrutura era essencial, mas muitas famílias continuavam sem renda suficiente. Construir um bairro melhor também exige pensar em quem consegue viver nele."

    jump escolha_ato6

label ato6_opcao_b:
    scene cena35i with dissolve
    joao "Isso mesmo! A comunidade compreendeu que precisava encontrar caminhos para gerar renda e melhorar a vida dos próprios moradores."

    scene cena35j with dissolve
    tiago "Agora entendi. Mas como vocês descobriram o que estava deixando tanta gente sem dinheiro?"

    scene cena35k with dissolve
    joao "Essa foi a pergunta que começou a mudar a história econômica do Conjunto Palmeiras."

    jump ato_07

label ato_07:
    
    scene cena35k with dissolve
    joao "Naquela época, os moradores começaram a se reunir para entender por que o bairro continuava pobre."

    joao "E sabe o que descobriram? Uma parte importante do dinheiro que as famílias recebiam era gasta fora do Conjunto Palmeiras."

    scene cena35l with dissolve
    tiago "Quer dizer que o dinheiro entrava no bairro, mas ia embora quando as pessoas faziam suas compras?"

    scene cena35m with dissolve
    joao "Você percebeu bem. Muitos produtos eram comprados fora, enquanto os pequenos comerciantes e produtores daqui tinham dificuldade para vender."

    joao "Além disso, quem trabalhava com costura, calçados ou pequenos serviços encontrava muitas dificuldades para conseguir crédito nos bancos tradicionais."

    scene cena35n with dissolve
    tiago "Então o problema não era apenas a falta de dinheiro, mas também a dificuldade de fazer esse dinheiro circular aqui dentro!"

    scene cena35o with dissolve
    joao "Isso mesmo. Foi por causa desse diagnóstico que a comunidade começou a discutir formas de fortalecer a produção e o consumo local."
    scene cena35p with dissolve
    joao "Agora me diz, Tiago: por que você acha que foi tão importante criar uma solução financeira ligada à própria comunidade?"

    jump escolha_ato7

label escolha_ato7:
    
    menu:
        "Porque era preciso oferecer crédito e fortalecer os negócios e o consumo do bairro.":
            jump ato7_opcao_b

        "Porque ampliar os serviços bancários tradicionais seria suficiente para atender às necessidades econômicas do bairro.":
            jump ato7_opcao_a

label ato7_opcao_a:
    scene cena35q with dissolve
    joao "Uma agência bancária poderia oferecer serviços, mas isso não garantiria crédito adequado aos pequenos produtores nem fortaleceria automaticamente nossa economia."

    jump escolha_ato7

label ato7_opcao_b:
    scene cena35r with dissolve
    joao "Esse era o desafio! A comunidade entendeu que precisava de uma instituição comprometida com as necessidades dos moradores e com o desenvolvimento do próprio território."

    scene cena35s with dissolve
    tiago "E foi daí que surgiu o Banco Palmas?"

    scene cena35t with dissolve
    joao "Foi justamente daí. Depois de muitas reuniões e debates, em janeiro de 1998, nasceu o Banco Palmas, uma iniciativa comunitária voltada para fortalecer a economia do Conjunto Palmeiras."


    joao "O Banco Palmas nasceu da organização dos moradores. Era uma resposta construída por quem conhecia os problemas do bairro e queria encontrar soluções coletivas."

    narrador "{i}SABER MAIS: O Banco Palmas foi criado em janeiro de 1998, a partir da trajetória de organização comunitária do Conjunto Palmeiras, para estimular o crédito e a economia local.{/i}"

    scene cena35u with fade
    tiago "Impressionante, Seu João! Primeiro vocês lutaram pela infraestrutura e depois criaram uma alternativa para fortalecer a economia."
    scene cena35v
    joao "E o Banco Palmas continuou desenvolvendo novas ferramentas, como o Palmacard e, posteriormente, a moeda social Palma."
    scene cena35w
    tiago "Quero entender como essas ferramentas funcionavam!"
    scene cena35x
    joao "Então procure Joaquim Melo, na Associação dos Moradores. Ele pode te explicar melhor como essas ideias foram colocadas em prática."
    scene cena35y
    tiago "Vou conversar com ele. Obrigado por me contar tudo isso, Seu João!"

    jump ato_08

label ato_08:
    # ATO 8 — PALMACARD: PRIMEIROS PASSOS DAS FINANÇAS SOLIDÁRIAS.
    # Tiago conhece Joaquim Melo na ASMOCONP, em 2026.
    # As cenas 48 a 52 ilustram a explicação sobre o Palmacard.

    scene black with fade
    centered "{color=#FFFFFF}{size=62}{b}MAIS TARDE...{/b}{/size}\n{size=32}Associação dos Moradores — ASMOCONP{/size}{/color}"

    scene cena36 with fade
    tiago "Olá! O senhor é o Joaquim Melo?"
    scene cena36a
    joaquim "Sou eu mesmo! Olá, rapaz. Como posso ajudar?"
    scene cena36b
    tiago "Sou Tiago. O Seu João me indicou o senhor. Queria entender melhor como funcionavam as soluções criadas pelo Banco Palmas."

    scene cena36c with dissolve
    joaquim "Prazer, Tiago! Pode perguntar."
    scene cena36d with dissolve
    tiago "O banco oferecia crédito, certo? Mas como isso ajudava alguém que precisava comprar alguma coisa e não tinha dinheiro na hora?"
    scene cena36e with dissolve
    joaquim "Uma das soluções foi o Palmacard, um cartão popular de crédito pensado para as compras no comércio do próprio bairro."

    scene cena36f with dissolve
    joaquim "Pense numa costureira que tem roupas para vender, mas cujos clientes só conseguem pagar depois. Uma alternativa de crédito poderia ajudá-la a vender mais."

    scene cena36g with dissolve
    joaquim "A ideia do cartão surgiu nas discussões da comunidade. Queríamos facilitar as compras dos moradores e fortalecer os estabelecimentos daqui."

    scene cena36h with dissolve
    tiago "Entendi! O Palmacard ajudava tanto quem precisava comprar quanto quem precisava vender."

    jump escolha_ato8

label escolha_ato8:
    menu:
        "O principal objetivo do Palmacard era oferecer um cartão alternativo, independentemente de onde as compras fossem feitas.":
            jump ato8_opcao_a

        "O Palmacard facilitava compras a crédito e fortalecia o comércio local.":
            jump ato8_opcao_b

label ato8_opcao_a:
    scene cena36i with dissolve

    joaquim "Não era apenas uma questão de criar outro cartão, Tiago. O importante era oferecer uma alternativa de crédito ligada à realidade do bairro e incentivar as compras nos nossos estabelecimentos."

    jump escolha_ato8

label ato8_opcao_b:
    scene cena36j with dissolve

    joaquim "Essa era a proposta! O Palmacard estimulava as compras a crédito entre os moradores e os comerciantes participantes. Assim, ajudava a fortalecer os pequenos negócios e a economia local."

    narrador "{i}SABER MAIS: O Palmacard foi um cartão popular de crédito. A moeda social Palma surgiu em outra etapa da trajetória das finanças solidárias. São instrumentos diferentes.{/i}"

    scene cena36k with dissolve
    tiago "Agora entendi! Mas o Palmacard era a mesma coisa que a moeda social Palma?"
    scene cena36l with dissolve
    joaquim "Não, Tiago. O Palmacard facilitava compras a crédito. Já a moeda Palma surgiu depois, com outra proposta: incentivar a circulação da riqueza dentro da comunidade."
    scene cena36m with dissolve
    tiago "Uma moeda criada pelo próprio bairro? Como isso funcionava?"

    jump ato_09

label ato_09:
    # ATO 9 — A MOEDA SOCIAL PALMA
    # Joaquim continua a conversa com Tiago na ASMOCONP.
   
    scene cena36n with dissolve

    joaquim "Vou te dar um exemplo."

    joaquim "Pense numa mercearia que vende arroz, feijão e outros produtos. O comerciante precisa de clientes para manter seu negócio funcionando."

    scene cena54 with dissolve
    joaquim "Quando os moradores compram ali, o comerciante também pode utilizar o dinheiro recebido para comprar de outros produtores do bairro. Assim, os recursos circulam entre os negócios locais."

    scene cena55 with dissolve
    tiago "Entendi! Mas os comerciantes podiam confiar na moeda Palma? Ela tinha valor de verdade?"
    scene cena55a with dissolve
    joaquim "Sim! A Palma tinha valor equivalente ao real, com lastro e regras de conversão. Não era dinheiro de brinquedo. Você entendeu a ideia?"
    
    jump escolha_ato9

label escolha_ato9:
    menu:
        "A moeda Palma incentivava o comércio local e a circulação da riqueza no bairro.":
            jump ato9_opcao_b

        "A finalidade principal da Palma era substituir o real como meio de pagamento, sem priorizar o comércio do bairro.":
            jump ato9_opcao_a

label ato9_opcao_a:
    scene cena56 with dissolve

    joaquim "Não era para substituir o real em todas as situações, Tiago. A Palma tinha circulação territorial e buscava fortalecer as trocas entre os moradores e comerciantes participantes."

    jump escolha_ato9

label ato9_opcao_b:
    scene cena57 with dissolve

    joaquim "É por aí. Ao incentivar as compras nos estabelecimentos locais, a moeda social ajudava a fortalecer a economia e os laços de confiança da comunidade."

    narrador "{i}SABER MAIS: A moeda social Palma tinha paridade com o real, lastro e regras de conversão. Sua circulação territorial buscava fortalecer a economia comunitária.{/i}"

    scene cena57a with dissolve

    tiago "Faz sentido! O Banco Palmas criou diferentes ferramentas para ajudar os moradores e manter a renda circulando no bairro."
    scene cena57b with dissolve
    joaquim "Isso mesmo! E, com o passar dos anos, também surgiram ferramentas digitais para ampliar essas possibilidades."
    scene cena57c with dissolve
    tiago "Ferramentas digitais? Como assim?"

    jump ato_10

label ato_10:
    # ATO 10 — FINANÇAS E TECNOLOGIA
    # Presente: 2026.
    # Tiago conhece as ferramentas digitais das finanças solidárias.

    scene cena57d with dissolve
    joaquim "Com o tempo, o Banco Palmas também passou a utilizar ferramentas digitais. Quer conhecer um pouco dessa história?"
    scene cena57e with dissolve
    tiago "Quero sim! Nunca imaginei que um banco comunitário também trabalhasse com tecnologia."
    scene black with fade
    narrador "Joaquim acompanha Tiago até um espaço de inovação comunitária, onde um jovem programador apresenta algumas das ferramentas digitais ligadas às finanças solidárias."

    scene cena58 with dissolve
    programador "Olá, Tiago! O Joaquim comentou que você estava conhecendo a história do Banco Palmas."
    scene cena58a with dissolve
    tiago "Estou! Ele acabou de me explicar como funcionavam o Palmacard e a moeda Palma. Mas o que mudou com a chegada da tecnologia?"
    scene cena58b with dissolve
    programador "Uma das novidades foi o e-dinheiro, uma plataforma que permite realizar operações financeiras digitais ligadas à rede de bancos comunitários."

    scene cena59 with dissolve
    tiago "Então as pessoas não precisam mais utilizar apenas cartões ou moedas de papel?"
    scene cena59a with dissolve
    programador "Sim. As ferramentas digitais ampliam as possibilidades de movimentar recursos e realizar pagamentos."
    scene cena59b with dissolve
    tiago "Mas isso é diferente dos aplicativos dos bancos tradicionais?"

    scene cena60 with dissolve
    joaquim "A tecnologia pode até oferecer funções parecidas. A diferença está também nos objetivos e em quem ela busca beneficiar."

    joaquim "Para nós, o importante é que essas ferramentas ajudem a atender às necessidades da comunidade. Entendeu, Tiago?"

    jump escolha_ato10

label escolha_ato10:
    menu:
        "Uma tecnologia financeira pode ser considerada social principalmente pela modernização e facilidade de uso de suas funções.":
            jump ato10_opcao_a

        "Uma tecnologia social também deve considerar quem participa dela e quem recebe seus benefícios.":
            jump ato10_opcao_b

label ato10_opcao_a:
    scene cena61 with dissolve

    programador "As funções são importantes, Tiago, mas precisamos olhar além delas. Uma tecnologia também deve ser avaliada pelas necessidades que atende e pelas pessoas que beneficia."

    jump escolha_ato10

label ato10_opcao_b:
    scene cena62 with dissolve

    programador "Muito bem! Uma tecnologia social busca responder a problemas concretos e envolver a comunidade na construção ou adaptação das soluções."

    narrador "{i}SABER MAIS: Tecnologia social envolve soluções desenvolvidas ou adaptadas em interação com a população, buscando inclusão e melhoria da qualidade de vida.{/i}"

    scene cena62a with dissolve

    tiago "Que interessante! O bairro encontrou maneiras de usar a tecnologia para fortalecer sua economia."
    scene cena62c with dissolve
    tiago "Mas estou pensando numa coisa... Minha mãe continua preocupada com a conta de luz. Será que existe alguma iniciativa comunitária relacionada à energia?"
    scene cena62d with dissolve
    joaquim "Existe, sim. Você precisa conhecer a PalmaSolar, uma iniciativa de energia solar comunitária aqui do Palmeiras."
    scene cena62e with dissolve
    tiago "PalmaSolar? Nunca tinha ouvido falar!"
    scene cena62f with dissolve
    joaquim "Converse com sua mãe sobre essa possibilidade. Vale conhecer o projeto e descobrir como ele funciona."
    scene cena62g with dissolve
    tiago "Obrigado, Seu Joaquim! Vou contar para ela o que aprendi."

    jump ato_11

label ato_11:
    # ATO 11 — DE VOLTA AO PROBLEMA INICIAL

    scene black with fade
    centered "{color=#FFFFFF}{size=60}{b}MAIS TARDE...{/b}{/size}\n{size=34}Casa de Tiago{/size}{/color}"

    narrador "Depois de conversar com Joaquim, Tiago volta para casa. Ele encontra Dona Maria preocupada com as despesas da família."

    scene cena63 with fade
    tiago "Mãe, hoje eu conheci várias soluções que o pessoal do bairro criou. E descobri uma coisa que talvez possa ajudar a gente!"

    scene cena64 with dissolve
    maria "O que foi, meu filho?"
    scene cena64a with dissolve
    tiago "Seu Joaquim me contou sobre a PalmaSolar, um projeto de energia solar comunitária."
    scene cena64b with dissolve
    maria "Energia solar? Mas a gente não tem dinheiro para instalar aquelas placas em casa, Tiago."

    scene cena65 with dissolve
    tiago "Pelo que entendi, a ideia é justamente buscar uma alternativa coletiva. Mas ainda precisamos descobrir como funciona."
    scene cena65a with dissolve
    maria "Seria uma ajuda enorme se conseguíssemos diminuir o peso da conta de luz. Só não podemos contar com uma economia antes de saber as condições."

    jump escolha_ato11

label escolha_ato11:
    menu:
        "É melhor adiar a busca pela energia solar até termos dinheiro para instalar um sistema próprio.":
            jump ato11_opcao_a

        "Vamos conhecer a PalmaSolar e descobrir se nossa família pode participar.":
            jump ato11_opcao_b

label ato11_opcao_a:
    scene cena66 with dissolve

    maria "Calma, filho. Não sabemos ainda quais são as condições. Antes de desistir, podemos procurar informações sobre o projeto e nossos direitos."

    jump escolha_ato11

label ato11_opcao_b:
    scene cena67 with dissolve

    maria "Vamos procurar informações, sim! Se essa iniciativa puder ajudar nossa família, vale a pena entender como funciona."

    if renpy.loadable("images/cena67a.jpg") or renpy.loadable("cena67a.jpg"):
        scene cena67a with dissolve
    else:
        scene cena67 with dissolve
    scene cena67b with dissolve
    tiago "Mãe, antes de irmos até lá, quero entender uma coisa: como uma usina pode ajudar várias casas que nem têm placas solares?"
    scene cena67c with dissolve
    maria "Essa é uma boa pergunta! Vamos procurar alguém que possa explicar as regras da geração compartilhada."

    jump ato_12

label ato_12:
    # ATO 12 — ENTENDENDO A GERAÇÃO COMPARTILHADA
    scene black with fade
    centered "{color=#FFFFFF}{size=60}{b}NO DIA SEGUINTE...{/b}{/size}\n{size=34}{/size}{/color}"

    narrador "Antes de visitar a PalmaSolar, Tiago busca orientações sobre geração compartilhada. Ele participa de uma conversa com uma especialista e uma liderança comunitária."

    scene cena68 with fade
    tiago "Bom dia! Estou pesquisando sobre a PalmaSolar, mas fiquei com uma dúvida. Como uma usina consegue beneficiar famílias que não têm painéis instalados em casa?"

    scene cena69 with dissolve
    especialista "Isso é possível por meio da geração distribuída e de modalidades como a geração compartilhada, previstas na regulamentação brasileira."
    scene cena69a with dissolve
    tiago "E essas regras existem há muito tempo?"
    scene cena69b with dissolve
    especialista "O sistema de compensação de energia foi criado pela ANEEL em 2012. Em 2015, a regulamentação passou a prever a geração compartilhada. Depois, a Lei 14.300, de 2022, estabeleceu o marco legal da micro e minigeração distribuída."

    scene cena70 with dissolve
    lideranca "Mas vamos explicar isso de um jeito simples. O que acontece com a eletricidade produzida por uma usina compartilhada?"
    
    jump escolha_ato12

label escolha_ato12:
    menu:
        "A energia é injetada na rede e pode gerar créditos para compensar o consumo dos participantes.":
            jump ato12_opcao_b

        "A usina precisaria de uma rede exclusiva para entregar a eletricidade diretamente às casas participantes.":
            jump ato12_opcao_a

label ato12_opcao_a:
    scene cena71 with dissolve

    especialista "Não é assim que funciona. A energia passa pela rede da distribuidora, e os créditos são contabilizados para compensar o consumo conforme as regras do sistema."

    jump escolha_ato12

label ato12_opcao_b:
    scene cena72 with dissolve

    especialista "Você entendeu o mecanismo. Na geração compartilhada, os participantes podem se organizar nos formatos previstos em lei. Os créditos são distribuídos entre as unidades participantes conforme as regras aplicáveis."

    narrador "{i}SABER MAIS: A compensação de energia não significa necessariamente zerar a conta de luz. Podem continuar existindo cobranças mínimas, componentes tarifários e outros custos.{/i}"

    if renpy.loadable("images/cena72a.jpg") or renpy.loadable("cena72a.jpg"):
        scene cena72a with dissolve
    else:
        scene cena72 with dissolve
    scene cena72b with dissolve
    tiago "Quer dizer que uma família pode participar de um projeto compartilhado sem precisar instalar os próprios painéis."
    scene cena72c with dissolve
    lideranca "Isso, desde que atenda às condições do projeto e às regras aplicáveis."
    scene cena72d with dissolve
    tiago "Acho que chegou a hora de conhecer a PalmaSolar pessoalmente!"
    scene cena72e with dissolve
    lideranca "Boa ideia! Lá você poderá saber mais sobre a usina e procurar informações sobre a participação das famílias."

    jump ato_13

label ato_13:
    # ATO 13 — VISITA À PALMASOLAR
    # Presente: 2026. A usina já existe.

    scene black with fade
    centered "{color=#FFFFFF}{size=60}{b}VISITA À PALMASOLAR{/b}{/size}\n{size=34}2026{/size}{/color}"

    narrador "Tiago visita a PalmaSolar para conhecer a iniciativa que Joaquim mencionou. Durante a visita, conversa com um morador sobre as dificuldades de instalar energia solar individualmente."

    scene cena73 with fade
    morador "Eu mesmo já pensei em colocar painéis solares na minha casa, Tiago. Mas o orçamento que recebi foi de quinze mil reais!"
    scene cena73a with dissolve
    tiago "Nossa! É um valor muito alto para quem já tem dificuldade de pagar as contas."
    scene cena73b with dissolve
    morador "Pois é. Para muitas famílias, comprar e instalar um sistema próprio está fora do orçamento."

    scene cena74 with dissolve
    tiago "Então a ideia de uma usina comunitária é justamente buscar uma solução que não dependa de cada família comprar suas próprias placas?"
    scene cena74a with dissolve
    morador "Esse é um dos benefícios possíveis da geração compartilhada. Em vez de cada pessoa precisar instalar um sistema individual, existe uma estrutura coletiva."

    jump escolha_ato13

label escolha_ato13:
    menu:
        "Mesmo em uma usina compartilhada, cada família precisaria instalar um sistema solar próprio.":
            jump ato13_opcao_a

        "Uma usina compartilhada pode beneficiar participantes sem exigir painéis em cada casa.":
            jump ato13_opcao_b

label ato13_opcao_a:
    scene cena75 with dissolve

    morador "Não necessariamente, Tiago. Justamente por isso a geração compartilhada é importante: ela pode permitir a participação de famílias que não têm condições de instalar um sistema individual."
    scene cena75a with dissolve
    tiago "Entendi. Uma alternativa que exige um investimento muito alto acaba deixando muita gente de fora."

    jump escolha_ato13

label ato13_opcao_b:
    scene cena76 with dissolve

    morador "Essa é a vantagem. A geração compartilhada pode ampliar o acesso aos benefícios da energia solar. Mas cada projeto tem suas condições de participação."
    scene cena76a with dissolve
    tiago "É impressionante pensar que a comunidade conseguiu construir uma iniciativa como essa!"
    scene cena76b with dissolve
    morador "E essa história começou antes da sua visita. A PalmaSolar já estava aqui em 2025."

    scene cena77a with dissolve
    tiago "Agora entendo melhor a importância desse projeto. Mas ainda preciso descobrir se minha mãe e eu podemos participar."
    scene cena77b with dissolve
    morador "O melhor caminho é conversar com a equipe responsável e conhecer as regras e as condições de adesão."

    narrador "{i}SABER MAIS: O orçamento de R$ 15 mil citado pelo personagem é fictício. Ele ilustra a dificuldade de acesso à energia solar individual para famílias de baixa renda, sem representar um preço confirmado pela dissertação.{/i}"
    scene cena77c with dissolve
    tiago "Vou conversar com minha mãe e voltar com ela para saber mais."

    jump ato_14

label ato_14:
    # ATO 14 — COMO FUNCIONA A PARTICIPAÇÃO NA PALMASOLAR
    scene black with fade
    narrador "Depois da primeira visita, Tiago conta a Dona Maria o que descobriu. No dia seguinte, os dois voltam à PalmaSolar para conversar com a equipe responsável pelo projeto."

    scene cena78 with dissolve
    operador "Sejam bem-vindos! Vou explicar um pouco do funcionamento da usina."
    scene cena78a with dissolve
    operador "Os painéis captam a energia solar e geram eletricidade. Os inversores convertem a corrente contínua em corrente alternada, adequada à conexão com a rede da distribuidora."
    scene cena78c with dissolve
    operador "Sim, Tiago. Os créditos podem compensar parte do consumo das unidades participantes, conforme as regras aplicáveis."

    scene cena79 with dissolve
    maria "Então, se a gente participar, nossa conta de luz vai ficar de graça?"

    scene cena80 with dissolve
    tiago "Não necessariamente, mãe. A especialista explicou que algumas cobranças podem continuar aparecendo na fatura."
    scene cena80a with dissolve
    maria "Entendi. Então precisamos saber quanto poderíamos economizar de verdade."

    scene cena81 with dissolve
    operador "Essa é uma pergunta importante. Também é necessário conhecer as condições do projeto, verificar se há possibilidade de adesão e entender os custos e benefícios envolvidos."

    operador "A proposta comunitária também dialoga com as experiências de finanças solidárias do bairro. Mas cada família precisa avaliar suas próprias condições. Entendeu, Tiago?"

    jump escolha_ato14

label escolha_ato14:
    menu:
        "É preciso conhecer os critérios, os custos e a economia possível antes de solicitar participação.":
            jump ato14_opcao_b

        "O cadastro seria suficiente para garantir a compensação integral da conta, sem avaliar outras cobranças.":
            jump ato14_opcao_a

label ato14_opcao_a:
    scene cena82 with dissolve

    maria "Não é bem assim, filho. Precisamos verificar os requisitos e entender quais valores continuariam sendo cobrados. Não dá para assumir que a conta vai desaparecer."

    jump escolha_ato14


label ato14_opcao_b:
    scene cena83 with dissolve

    operador "Esse é o caminho. O primeiro passo é conhecer as condições de participação e solicitar uma avaliação. A aprovação depende dos critérios e da disponibilidade do projeto."
    scene black with fade
    narrador "Tiago e Dona Maria apresentam uma solicitação de participação. Eles entendem que ainda precisarão aguardar a avaliação e que a economia não é automática."

    scene cena83b with dissolve
    maria "Agora precisamos acompanhar a resposta. Tomara que essa seja uma alternativa para aliviar nossas despesas."
    scene cena83c with dissolve
    tiago "Também espero, mãe. E se conseguirmos economizar, vai sobrar um pouco mais para a alimentação e outras necessidades."
    scene cena83d with dissolve
    maria "É por isso que vale a pena procurar soluções que realmente façam diferença na vida das famílias."

    narrador "{i}SABER MAIS: A geração comunitária de energia e as finanças solidárias podem contribuir para o desenvolvimento local. Os benefícios dependem das condições concretas de cada iniciativa e não são garantidos automaticamente.{/i}"

    jump ato_15



label ato_15:
    # ATO 15 — A CONTA NA MESA
    # Desfecho ficcional da investigação de Tiago.

    scene black with fade
    centered "{color=#FFFFFF}{size=60}{b}ALGUNS MESES DEPOIS{/b}{/size}\n{size=34}2026{/size}{/color}"

    narrador "A solicitação de Dona Maria e Tiago foi aprovada. Depois de alguns meses de participação, os dois voltam a conferir as despesas com energia."

    scene cena84 with fade
    maria "Tiago, vem ver! Comparei nossos gastos deste mês com os de antes da participação no projeto."
    scene cena84a with dissolve
    tiago "E aí, mãe? Conseguimos economizar?"
    scene cena84b with dissolve
    maria "Conseguimos, sim! A conta não desapareceu, mas o gasto total com energia diminuiu."
    scene cena84c with dissolve
    tiago "Que notícia boa! Assim fica um pouco mais fácil organizar o dinheiro da comida e das outras despesas."
    scene cena84d with dissolve
    maria "É um alívio, meu filho. E pensar que tudo começou quando você decidiu procurar uma explicação para aquela conta tão alta!"
    scene black with dissolve
    narrador "Animado com o resultado, Tiago compartilha a novidade com sua avó e com Joaquim Melo."

    scene cena85 with dissolve
    francisca "Lembra quando te contei como o povo lutou para construir suas casas e conquistar o canal?"
    scene cena85a with dissolve
    tiago "Lembro, vó! Foi conhecendo essa história que comecei a entender a importância da organização comunitária."
    scene cena85b with dissolve
    francisca "Pois é. O Palmeiras enfrentou problemas diferentes ao longo dos anos, mas muitas conquistas nasceram da união dos moradores."

    scene cena86 with dissolve
    joaquim "E essas experiências mostram que tecnologia não é só equipamento ou aplicativo. Também envolve escolhas, organização e participação das pessoas."
    scene cena86a with dissolve
    joaquim "O canal, o Banco Palmas e a PalmaSolar são iniciativas diferentes, mas todas ajudam a pensar em como uma comunidade pode enfrentar seus próprios desafios."

    scene cena87 with dissolve
    tiago "Hoje consigo perceber que a solução para a nossa conta de luz não apareceu do nada. Ela faz parte de uma história de muitas pessoas que se organizaram antes de mim."
    scene cena87a with dissolve
    tiago "E o mais importante é que outras famílias também possam conhecer essas possibilidades e participar das decisões que afetam suas vidas."

    jump escolha_ato15


label escolha_ato15:
    menu:
        "Como cada território tem uma realidade própria, as soluções do Palmeiras não seriam úteis como referência para outras comunidades.":
            jump ato15_opcao_a

        "Outras comunidades podem aprender com o Palmeiras e criar soluções adequadas às suas próprias necessidades.":
            jump ato15_opcao_b


label ato15_opcao_a:
    scene cena88 with dissolve

    francisca "Cada comunidade tem seus próprios problemas, Tiago. Mas conhecer a história de outras pessoas pode ajudar a encontrar novos caminhos."
    scene cena88a with dissolve
    francisca "O importante não é copiar tudo exatamente. É aprender com as experiências e construir soluções que façam sentido para cada lugar."

    jump escolha_ato15


label ato15_opcao_b:
    

    narrador "{b}VITÓRIA!{/b} Tiago começou sua investigação preocupado com a conta de luz de Dona Maria. Ao conhecer a história do Conjunto Palmeiras, descobriu alternativas comunitárias e procurou uma solução para sua família."

    narrador "Neste desfecho ficcional, a família conseguiu reduzir seus gastos com energia por meio da participação na PalmaSolar."

    narrador "As conquistas apresentadas no jogo pertencem à história coletiva do Conjunto Palmeiras. Tiago não criou o canal, o Banco Palmas ou a PalmaSolar: ele aprendeu com essas experiências."

    narrador "{i}SABER MAIS: Justiça energética não significa apenas produzir eletricidade limpa. Também envolve acesso, capacidade de pagamento, participação da população e distribuição dos benefícios.{/i}"

    narrador "{i}NOTA: Os personagens, diálogos e escolhas são dramatizações educativas. A participação de Tiago e Dona Maria na PalmaSolar e a redução de suas despesas são elementos ficcionais, não resultados empíricos apresentados pela dissertação.{/i}"

    # Fotografias reais opcionais do epílogo.
    # Exibir somente registros autênticos, quando disponíveis.

    if renpy.loadable("images/foto_real_palmasolar.jpg") or renpy.loadable("foto_real_palmasolar.jpg"):
        scene foto_real_palmasolar with fade
        narrador "{i}Registro real da PalmaSolar — conferir autoria e autorização de uso.{/i}"

    if renpy.loadable("images/foto_real_banco_palmas.jpg") or renpy.loadable("foto_real_banco_palmas.jpg"):
        scene foto_real_banco_palmas with dissolve
        narrador "{i}Registro real do Banco Palmas — conferir autoria e autorização de uso.{/i}"

    if renpy.loadable("images/foto_real_natal.jpg") or renpy.loadable("foto_real_natal.jpg"):
        scene foto_real_natal with dissolve
        narrador "{i}Registro de decoração natalina documentada em 2025. Não há comprovação de que toda a energia utilizada na festa tenha sido fornecida pela usina.{/i}"

    scene black with fade
    centered "{color=#FFFFFF}{size=64}{b}A FAÍSCA DO PALMEIRAS{/b}{/size}\n\n{size=38}FIM — UMA HISTÓRIA DE SOLUÇÕES COLETIVAS{/size}{/color}"

    centered "{color=#FFFFFF}{size=38}{b}Jogo educativo — Computadores e Sociedade | UFRJ{/b}{/size}\n{size=28}Base histórica: dissertação de Joana Yglesias e Silva (2026){/size}{/color}"

    return


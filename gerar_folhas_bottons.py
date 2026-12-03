import os
import sys
import glob
from PIL import Image, ImageDraw

def salvar_pdf_seguro(paginas, nome_base, resolution=300.0):
    nome_saida = nome_base
    contador = 1
    nome_puro, ext = os.path.splitext(nome_base)
    while True:
        try:
            if len(paginas) == 1:
                paginas[0].save(nome_saida, 'PDF', resolution=resolution)
            else:
                paginas[0].save(nome_saida, 'PDF', resolution=resolution, save_all=True, append_images=paginas[1:])
            return nome_saida
        except PermissionError:
            nome_saida = f"{nome_puro}_{contador}{ext}"
            contador += 1
            if contador > 10:
                raise PermissionError("Feche o arquivo PDF aberto para poder regerá-lo.")

def gerar_folha_bottons(
    alvos=None,
    diametro_corte_mm=35.0,     # Tamanho total do corte do papel (35mm = 3,5 cm)
    diametro_imagem_mm=25.0,    # Tamanho da imagem central (25mm para não pegar a dobra)
    cor_borda_cinza=(145, 145, 145), # Cor da borda cinza (idêntica ao Canva)
    linha_corte=True,           # Linha sutil externa no limite do corte
    cor_linha_corte=(180, 180, 180),
    espessura_linha=1,
    nome_saida_pdf='folha_bottons_35mm.pdf'
):
    if not alvos:
        alvos = ['recortes'] if os.path.exists('recortes') and os.listdir('recortes') else ['recortes_4x6', 'recortes_3x3']

    # 1. Coleta todas as imagens das pastas ou arquivos passados
    lista_arquivos = []
    extensoes = ('.jpg', '.jpeg', '.png', '.webp', '.bmp')
    for item in alvos:
        if os.path.isdir(item):
            for ext in ('*.jpg', '*.jpeg', '*.png', '*.webp', '*.bmp'):
                lista_arquivos.extend(sorted(glob.glob(os.path.join(item, ext))))
        elif os.path.isfile(item) and item.lower().endswith(extensoes):
            lista_arquivos.append(item)
        else:
            matches = sorted(glob.glob(item))
            lista_arquivos.extend([m for m in matches if m.lower().endswith(extensoes)])

    lista_arquivos = list(dict.fromkeys(lista_arquivos))
    if not lista_arquivos:
        print("Nenhuma imagem encontrada!")
        return

    # 2. Configurações da folha A4 em 300 DPI
    DPI = 300
    MM_TO_PX = DPI / 25.4
    A4_W_MM = 210.0
    A4_H_MM = 297.0
    A4_W_PX = int(round(A4_W_MM * MM_TO_PX))
    A4_H_PX = int(round(A4_H_MM * MM_TO_PX))

    diam_total_px = int(round(diametro_corte_mm * MM_TO_PX))
    diam_img_px = int(round(diametro_imagem_mm * MM_TO_PX))
    borda_largura_mm = (diametro_corte_mm - diametro_imagem_mm) / 2.0

    # 3. Cálculo automático de grade (5 colunas x 7 linhas para 35mm)
    espaco_min_mm = 3.0
    cols = int((A4_W_MM - espaco_min_mm) // (diametro_corte_mm + espaco_min_mm))
    rows = int((A4_H_MM - espaco_min_mm) // (diametro_corte_mm + espaco_min_mm))
    itens_por_pagina = cols * rows

    # Distribuição uniforme: espaço entre bottons é igual à distância até a borda
    espaco_x_px = (A4_W_PX - (cols * diam_total_px)) / (cols + 1)
    espaco_y_px = (A4_H_PX - (rows * diam_total_px)) / (rows + 1)

    print(f"Total de imagens carregadas: {len(lista_arquivos)}")
    print(f"Diâmetro total de corte: {diametro_corte_mm} mm (3,5 cm)")
    print(f"Diâmetro da imagem interna: {diametro_imagem_mm} mm")
    print(f"Espessura da borda cinza ao redor: {borda_largura_mm:.2f} mm")
    print(f"Grade: {cols} colunas x {rows} linhas = {itens_por_pagina} por folha A4")
    print(f"Espaçamento uniforme horizontal: {espaco_x_px / MM_TO_PX:.2f} mm")
    print(f"Espaçamento uniforme vertical: {espaco_y_px / MM_TO_PX:.2f} mm")

    # Máscaras circulares
    mask_outer = Image.new('L', (diam_total_px, diam_total_px), 0)
    ImageDraw.Draw(mask_outer).ellipse((0, 0, diam_total_px - 1, diam_total_px - 1), fill=255)

    mask_inner = Image.new('L', (diam_img_px, diam_img_px), 0)
    ImageDraw.Draw(mask_inner).ellipse((0, 0, diam_img_px - 1, diam_img_px - 1), fill=255)

    # 4. Construção das páginas
    paginas = []
    offset_interno = (diam_total_px - diam_img_px) // 2

    for i in range(0, len(lista_arquivos), itens_por_pagina):
        lote = lista_arquivos[i:i + itens_por_pagina]
        pagina = Image.new('RGB', (A4_W_PX, A4_H_PX), (255, 255, 255))
        draw_pag = ImageDraw.Draw(pagina)

        for idx, img_path in enumerate(lote):
            r = idx // cols
            c = idx % cols
            
            x = int(round(espaco_x_px + c * (diam_total_px + espaco_x_px)))
            y = int(round(espaco_y_px + r * (diam_total_px + espaco_y_px)))

            try:
                # 1. Desenha o círculo externo cinza (a borda de corte)
                draw_pag.ellipse(
                    (x, y, x + diam_total_px - 1, y + diam_total_px - 1),
                    fill=cor_borda_cinza
                )

                # 2. Cola a imagem redimensionada circular exatamente no centro
                im = Image.open(img_path).convert('RGB')
                im_redimensionada = im.resize((diam_img_px, diam_img_px), Image.Resampling.LANCZOS)
                pagina.paste(im_redimensionada, (x + offset_interno, y + offset_interno), mask_inner)

                # 3. Desenha a linha sutil externa de corte
                if linha_corte:
                    draw_pag.ellipse(
                        (x, y, x + diam_total_px - 1, y + diam_total_px - 1),
                        outline=cor_linha_corte,
                        width=espessura_linha
                    )
            except Exception as e:
                print(f"Erro em {img_path}: {e}")

        paginas.append(pagina)

    # 5. Salvar PDF e Preview
    pdf_salvo = salvar_pdf_seguro(paginas, nome_saida_pdf, resolution=300.0)

    try:
        preview = paginas[0].copy()
        preview.thumbnail((800, 1130))
        preview.save('preview_folha.jpg', quality=85)
    except Exception:
        pass

    print(f"\nFinalizado com sucesso!")
    print(f"-> PDF pronto para impressão: {pdf_salvo} ({len(paginas)} página(s))")
    print(f"-> Miniatura atualizada: preview_folha.jpg")

if __name__ == '__main__':
    argumentos = sys.argv[1:] if len(sys.argv) > 1 else None
    gerar_folha_bottons(alvos=argumentos)

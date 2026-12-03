import os
import sys
import glob
import base64
import ctypes
import webview


def get_base_dir():
    """Diretório dos arquivos embutidos no executável ou diretório atual."""
    if getattr(sys, 'frozen', False):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))


def get_working_dir():
    """Diretório onde o .exe está localizado."""
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def get_documents_dir():
    """Retorna a pasta Documentos real do usuário no Windows (compatível com OneDrive)."""
    try:
        buf = ctypes.create_unicode_buffer(260)
        # CSIDL_PERSONAL = 5 (Meus Documentos)
        if ctypes.windll.shell32.SHGetFolderPathW(None, 5, None, 0, buf) == 0 and buf.value:
            return buf.value
    except Exception:
        pass
    return os.path.join(os.path.expanduser('~'), 'Documents')


def get_user_botton_dir():
    """Pasta acessível do usuário em Documentos\\BottonMaker."""
    pasta = os.path.join(get_documents_dir(), 'BottonMaker')
    try:
        os.makedirs(os.path.join(pasta, 'recortes'), exist_ok=True)
    except Exception:
        pass
    return pasta


def listar_imagens_pasta(pasta):
    imagens = []
    if os.path.exists(pasta):
        for ext in ('*.jpg', '*.jpeg', '*.png', '*.webp', '*.bmp'):
            for f in sorted(glob.glob(os.path.join(pasta, ext))):
                try:
                    with open(f, 'rb') as fp:
                        b64 = base64.b64encode(fp.read()).decode('utf-8')
                        ext_l = f.lower()
                        if ext_l.endswith('.png'):
                            mime = 'image/png'
                        elif ext_l.endswith('.webp'):
                            mime = 'image/webp'
                        else:
                            mime = 'image/jpeg'
                        imagens.append(f'data:{mime};base64,{b64}')
                except Exception:
                    pass
    return imagens


class BottonApi:
    def __init__(self):
        self.window = None

    def get_images(self):
        """Carrega imagens da pasta recortes/ (local ou Documentos\\BottonMaker\\recortes)."""
        work_dir = get_working_dir()
        user_recortes = os.path.join(get_user_botton_dir(), 'recortes')
        local_recortes = os.path.join(work_dir, 'recortes')

        # 1. Prioriza pasta recortes ao lado do executável se tiver imagens
        imagens = listar_imagens_pasta(local_recortes)
        pasta_usada = local_recortes

        # 2. Caso contrário, busca em Documentos\BottonMaker\recortes
        if not imagens and os.path.normcase(user_recortes) != os.path.normcase(local_recortes):
            imagens = listar_imagens_pasta(user_recortes)
            pasta_usada = user_recortes

        return {
            "pasta": pasta_usada,
            "total": len(imagens),
            "imagens": imagens
        }

    def save_pdf(self, base64_data, filename='folha_bottons_35mm.pdf'):
        """Abre diálogo 'Salvar como' do Windows para o usuário escolher onde salvar o PDF."""
        default_dir = get_user_botton_dir()
        out_path = None

        try:
            if self.window is not None:
                result = self.window.create_file_dialog(
                    webview.FileDialog.SAVE,
                    directory=default_dir,
                    save_filename=filename,
                    file_types=('Arquivo PDF (*.pdf)',)
                )
                if not result:
                    return {"success": False, "cancelled": True}
                out_path = result[0] if isinstance(result, (list, tuple)) else str(result)
                if not out_path.lower().endswith('.pdf'):
                    out_path += '.pdf'
            else:
                out_path = os.path.join(default_dir, filename)

            if ',' in base64_data:
                base64_data = base64_data.split(',', 1)[1]
            data = base64.b64decode(base64_data)

            with open(out_path, 'wb') as fp:
                fp.write(data)

            return {"success": True, "path": out_path}
        except PermissionError:
            return {"success": False, "error": "O arquivo está aberto em outro programa. Feche-o e tente novamente."}
        except Exception as e:
            return {"success": False, "error": str(e)}


def find_icon(base_dir):
    for candidate in (
        os.path.join(base_dir, 'app_icon.ico'),
        os.path.join(base_dir, 'assets', 'app_icon.ico'),
    ):
        if os.path.exists(candidate):
            return candidate
    return None


def main():
    base_dir = get_base_dir()
    html_file = os.path.join(base_dir, 'editor_bottons.html')
    icon_file = find_icon(base_dir)

    api = BottonApi()

    window = webview.create_window(
        title='BottonMaker Studio',
        url=html_file,
        js_api=api,
        width=1280,
        height=860,
        min_size=(960, 640),
        background_color='#0f172a'
    )
    api.window = window

    webview.start(icon=icon_file)


if __name__ == '__main__':
    main()

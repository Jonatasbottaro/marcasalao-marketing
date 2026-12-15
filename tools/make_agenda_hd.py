"""Agenda ilustrativa em alta resolucao para pecas verticais (HF-FIRST-06C).

Diagnostico 06C: a agenda do template (`make_agenda_media.write_agenda_png`)
nasce em 540x960 com fonte bitmap pequena; a composicao a amplia para
1080x1920 (upscale 2x) e o topo fica sob o headerOverlay — daí o corte do
titulo e a pixelizacao observados na candidata C.

Este gerador produz PNGs 1080x1920 (tamanho nativo da entrega) com tipografia
vetorial (Arial do sistema via drawtext do FFmpeg), titulo abaixo da faixa
segura do cabecalho (y>=210) e tres estados narrativos da mesma agenda:
`problema` (horarios fora de ordem/a confirmar), `solucao` (agenda do dia
organizada) e `beneficio` (um horario destacado). Tudo sintetico, sem dados
reais; o rotulo "Tela ilustrativa" pode ir no rodape quando solicitado.

Uso:
    python tools/make_agenda_hd.py --output <png> --variant solucao
"""

import argparse
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

WIDTH = 1080
HEIGHT = 1920
TITLE_Y = 210
CARD_X = 80
CARD_W = 920
CARD_H = 190
CARD_GAP = 45
FIRST_CARD_Y = 400

def _resolve_fonts():
    """Fontes TTF locais (Windows Arial ou DejaVu no CI/Linux), escapadas p/ filtro."""
    candidates = [
        ('C:/Windows/Fonts/arialbd.ttf', 'C:/Windows/Fonts/arial.ttf'),
        ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
         '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),
        ('/usr/share/fonts/TTF/DejaVuSans-Bold.ttf', '/usr/share/fonts/TTF/DejaVuSans.ttf'),
    ]
    for bold, regular in candidates:
        if os.path.isfile(bold) and os.path.isfile(regular):
            esc = lambda p: p.replace('\\', '/').replace(':', '\\:')
            return esc(bold), esc(regular)
    raise RuntimeError('nenhuma fonte TTF local encontrada (Arial/DejaVu) para a agenda HD')


_FONT_BOLD, _FONT_REG = None, None

VARIANTS = {
    'problema': {
        'title': 'HORÁRIOS ESPALHADOS',
        'title_color': '0xF5C107',
        'slots': [('11:00', 'Corte', 'a confirmar'), ('09:00', '—', 'sem horário'), ('10:30', '—', 'a confirmar')],
        'time_color': '0xF5C107',
    },
    'solucao': {
        'title': 'AGENDA DE HOJE',
        'title_color': '0xFFFFFF',
        'slots': [('09:00', 'Corte', 'agendado'), ('10:30', 'Coloração', 'agendado'), ('14:00', 'Manicure', 'agendado')],
        'time_color': '0xFFFFFF',
    },
    'beneficio': {
        'title': 'TUDO EM UM SÓ LUGAR',
        'title_color': '0xFFFFFF',
        'slots': [('10:30', 'Coloração', 'confirmado')],
        'time_color': '0xFFFFFF',
    },
}


def _esc(text):
    return str(text).replace('\\', '\\\\').replace("'", "'\\''").replace(':', '\\:')


def build_filter(variant):
    global _FONT_BOLD, _FONT_REG
    if _FONT_BOLD is None:
        _FONT_BOLD, _FONT_REG = _resolve_fonts()
    spec = VARIANTS[variant]
    parts = [f"color=c=0x14151F:s={WIDTH}x{HEIGHT}"]
    chain = [parts[0]]
    chain.append(
        f"drawtext=fontfile='{_FONT_BOLD}':text='{_esc(spec['title'])}':fontsize=60:"
        f"fontcolor={spec['title_color']}:x=(w-text_w)/2:y={TITLE_Y}")
    y = FIRST_CARD_Y
    if variant == 'beneficio':
        y = 620
    for time_text, service, status in spec['slots']:
        chain.append(f"drawbox=x={CARD_X}:y={y}:w={CARD_W}:h={CARD_H}:color=0x232838@1:t=fill")
        chain.append(
            f"drawtext=fontfile='{_FONT_BOLD}':text='{_esc(time_text)}':fontsize=58:"
            f"fontcolor={spec['time_color']}:x={CARD_X + 48}:y={y + 38}")
        chain.append(
            f"drawtext=fontfile='{_FONT_REG}':text='{_esc(service)}':fontsize=44:"
            f"fontcolor=0xF5F7FA:x={CARD_X + 48}:y={y + 112}")
        if status:
            chain.append(
                f"drawtext=fontfile='{_FONT_REG}':text='{_esc(status)}':fontsize=36:"
                f"fontcolor=0xB4C0D2:x=w-text_w-{CARD_X + 48}:y={y + 118}")
        y += CARD_H + CARD_GAP
    if variant == 'beneficio':
        chain.append(
            f"drawtext=fontfile='{_FONT_REG}':text='Agendamento online, agenda e profissionais':fontsize=42:"
            f"fontcolor=0xB4C0D2:x=(w-text_w)/2:y={y + 80}")
    if variant == 'solucao':
        chain.append(
            f"drawtext=fontfile='{_FONT_REG}':text='Tela ilustrativa':fontsize=36:"
            f"fontcolor=0x8A94A6:x=(w-text_w)/2:y=1580")
    return ','.join(chain)


def write_agenda_hd_png(path, variant):
    if variant not in VARIANTS:
        raise ValueError(f'variante invalida: {variant} (use {sorted(VARIANTS)})')
    ffmpeg = shutil.which('ffmpeg')
    if not ffmpeg:
        raise RuntimeError('ffmpeg nao encontrado no PATH; gere a agenda HD com FFmpeg disponivel')
    filters = subprocess.run([ffmpeg, '-hide_banner', '-filters'], capture_output=True, text=True, timeout=60)
    if ' drawtext ' not in f'\n{filters.stdout}\n' and ' drawtext\t' not in filters.stdout:
        raise RuntimeError('drawtext indisponivel neste ffmpeg (sem libfreetype); agenda HD requer build com drawtext')
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    filt = build_filter(variant)
    cmd = [ffmpeg, '-y', '-v', 'error', '-f', 'lavfi', '-i', filt, '-frames:v', '1', path]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if res.returncode != 0 or not os.path.isfile(path):
        raise RuntimeError(f'falha ao gerar agenda HD ({variant}): {(res.stderr or "").strip()[:400]}')
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True)
    parser.add_argument('--variant', choices=sorted(VARIANTS), required=True)
    args = parser.parse_args(argv)
    print(write_agenda_hd_png(args.output, args.variant))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

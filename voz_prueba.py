"""TOMA DE PRUEBA DE LA VOZ DE UN SHORT para que el usuario la apruebe (20-dic-2026). Graba la voz EXACTAMENTE como la
pedirá el montaje (presentador.py: texto sin exclamaciones, sin cola), así la toma que se aprueba es la misma que mide el
control de voz y la que usa el vídeo (fallo real del 20-dic: la toma de prueba llevaba 0,3 s de cola, tenía otra clave de
caché y el vídeo salió con otra toma de Tristán que el usuario no había oído). Pasa el control previo y Whisper large-v3.
Uso: python voz_prueba.py <carpeta del día> [N]  ->  shorts/voz_prueba.wav/.mp3 y voz_prueba.whisper.txt"""
import json
import subprocess
import sys
from pathlib import Path

import imageio_ffmpeg

import coletillas as COL
import previo
import voz

RAIZ = Path(__file__).parent


def main(carpeta, n=1):
    D = RAIZ / "dia" / carpeta / "shorts"
    S = json.loads((D / f"short_{n}.json").read_text(encoding="utf-8"))
    import shorts_guion as SG
    # 29-dic-2026: el texto que dicta el usuario se graba como él lo dice (sin exigir conectores)
    mal = SG.comas_seguidas(S["voz"]) if S.get("dictado_por_el_usuario") else SG.norma_voz(S["voz"])                       # 27-dic-2026, inquebrantable: así no se graba
    if mal:
        raise SystemExit("NO SE GRABA (NORMAS §4):\n" + "\n".join(mal))
    voz.AZURE_TEMP = str(S.get("voz_temperatura") or voz.AZURE_TEMP)
    voz.SIN_COMAS = bool(S.get("voz_sin_comas"))
    wav = D / "voz_prueba.wav"
    pal, dur = voz.locuta([{"di": COL.sin_exclamaciones(S["voz"])}], "normal", wav, cola=0.0)   # = montaje
    pv = previo.revisa(carpeta, n)
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-loglevel", "error", "-y", "-i", str(wav), "-b:a", "128k",
                    str(D / "voz_prueba.mp3")])
    from faster_whisper import WhisperModel
    segs, _ = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4).transcribe(
        str(wav), language="es", beam_size=5)
    oido = " ".join(s.text.strip() for s in segs)
    (D / "voz_prueba.whisper.txt").write_text(oido, encoding="utf-8")
    print("DUR", round(dur, 1), "comidas:", voz.palabras_comidas(pal))
    print("PREVIO:", json.dumps(pv, ensure_ascii=False))
    print("WHISPER:", oido)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1)

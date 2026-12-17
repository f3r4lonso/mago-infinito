"""Exporta lotes de animación para Matrix Studio. Solo usa la biblioteca estándar."""

import argparse
import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "matrix-heroes-referencias.json"
DEFAULT_OUTPUT = ROOT / "docs" / "lotes-heroes"
POSE_MARKER = " Pose: "
ACTION_LABELS = {
    "idle": "Reposo",
    "walk": "Caminar",
    "attack": "Ataque básico",
    "hurt": "Recibir golpe",
    "cast": "Lanzar poder",
    "buff": "Activar buff",
}
COMMON_MOTION = {
    "walk": (
        "Near foot planted forward and far foot behind, arms or held gear counter-swing slightly.",
        "Far foot planted forward and near foot behind, arms or held gear counter-swing the other way.",
    ),
    "hurt": (
        "Recoil backward with shoulders raised, elbows closing in and feet braced. No attacker or injury marks.",
        "Recover from the recoil, with knees slightly bent and arms or held gear returning toward guard.",
    ),
}


def build_pose_batch(reference, settings, hero_index):
    match = re.fullmatch(r"([a-z][a-z0-9_]*)_idle_01", reference["ID"])
    if not match:
        raise ValueError(f"ID de referencia inválido: {reference['ID']}")
    hero_id = match.group(1)
    title = reference["Titulo"]
    body, separator, initial_pose = reference["Prompt"].partition(POSE_MARKER)
    if not separator or not body.strip() or not initial_pose.strip():
        raise ValueError(f"Falta la pose base en el prompt de {hero_id}.")

    motion = {**COMMON_MOTION, **reference["Movimiento"]}
    prompts = []
    for action, label in ACTION_LABELS.items():
        if action == "idle":
            poses = [(2, "Keep the exact ready stance from the reference, with a tiny exhale: shoulders a fraction lower, same foot positions and held gear.")]
        else:
            pair = motion.get(action)
            if not isinstance(pair, (list, tuple)) or len(pair) != 2 or not all(
                isinstance(pose, str) and pose.strip() for pose in pair
            ) or pair[0] == pair[1]:
                raise ValueError(f"{hero_id}/{action} necesita dos poses distintas.")
            poses = list(enumerate(pair, start=1))
        for frame, pose in poses:
            entry = {
                "ID": f"{hero_id}_{action}_{frame:02d}",
                "Titulo": f"{title} · {label} {frame:02d}",
                "Descripcion": f"Pose {frame}/2. Adjunta la referencia aprobada {reference['ID']} de este héroe; conserva equipo, escala y paleta. Celda final: 96 × 96; pivote (48, 82).",
                "Prompt": (
                    f"{body} Match the input character's proportions, palette, facial features, outfit "
                    f"and equipment count; preserve the framing and ground anchor. Pose: {pose}"
                ),
            }
            if "PromptNegativo" in reference:
                entry["PromptNegativo"] = reference["PromptNegativo"]
            prompts.append(entry)

    # La referencia real viene de «Imagen inicial» en la interfaz, no del JSON.
    # No incluir input_image evita sobreescribir la subida al priorizar settings.
    pose_settings = {key: value for key, value in settings.items() if key != "input_image"}
    pose_settings.update(seed=20261300 + hero_index * 16, denoise=0.45)
    return hero_id, {
        "name": f"Mago Infinito · {title} · poses de pixel art",
        "settings": pose_settings,
        "prompts": prompts,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--heroe", help="Exportar solo el ID indicado, por ejemplo mage.")
    parser.add_argument("--salida", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    try:
        source = json.loads(SOURCE.read_text(encoding="utf-8-sig"))
        batches = dict(
            build_pose_batch(reference, source["settings"], index)
            for index, reference in enumerate(source["prompts"])
        )
        if len(batches) != len(source["prompts"]):
            raise ValueError("Hay IDs de héroe duplicados.")
        if args.heroe:
            if args.heroe not in batches:
                raise ValueError(f"ID desconocido: {args.heroe}. Opciones: {', '.join(batches)}.")
            batches = {args.heroe: batches[args.heroe]}

        payloads = {
            args.salida / f"matrix-poses-{key}.json": json.dumps(batch, ensure_ascii=False, indent=2) + "\n"
            for key, batch in batches.items()
        }
        # Comprobar todos los destinos antes de escribir para no pisar poses editadas.
        for path, text in payloads.items():
            if path.exists() and path.read_text(encoding="utf-8-sig") != text:
                raise ValueError(f"Ya existe un archivo distinto: {path}. Elige otra ruta con --salida.")
        args.salida.mkdir(parents=True, exist_ok=True)
        for path, text in payloads.items():
            if not path.exists():
                with path.open("x", encoding="utf-8") as stream:
                    stream.write(text)
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(1, f"Error: {error}\n")

    print(f"{len(batches)} lotes, {sum(len(batch['prompts']) for batch in batches.values())} poses: {args.salida}")


if __name__ == "__main__":
    main()

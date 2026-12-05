import csv
import re
import sys
from collections import Counter
from pathlib import Path

VALID_TIPOS = {"FR", "NFR", "R", "D"}
VALID_MOSCOW = {"Must", "Should", "Could", "Won't"}
VALID_KANO_BASE = {
    "Básica / Umbral",
    "Unidimensional (esperada)",
    "Atractiva / Encantadora",
    "Indiferente",
    "Cuestionable",
    "Inverso",
}


def normalizar_categoria_kano(valor: str) -> str:
    texto = (valor or "").strip()
    if texto.startswith("Hipótesis del equipo, no obtenida de respuestas de usuarios:"):
        texto = texto.split(":", 1)[1].strip()
    elif texto.startswith("Hipótesis:"):
        texto = texto.split(":", 1)[1].strip()
    return texto


def leer_csv(ruta: Path) -> tuple[list[dict[str, str]], list[str]]:
    if not ruta.exists():
        return [], [f"No existe el archivo requerido: {ruta}"]
    with ruta.open("r", encoding="utf-8", newline="") as f:
        lector = csv.DictReader(f)
        if lector.fieldnames is None:
            return [], [f"El archivo CSV está vacío o sin encabezados: {ruta}"]
        filas = []
        for num_fila, fila in enumerate(lector, start=2):
            limpia = {
                (k.strip() if k is not None else ""): (v.strip() if v is not None else "")
                for k, v in fila.items()
            }
            if any(limpia.values()):
                limpia["_fila"] = str(num_fila)
                filas.append(limpia)
        return filas, []


def verificar(base_dir: Path) -> tuple[bool, list[str]]:
    errores: list[str] = []

    rc_path = base_dir / "requisitos_crudos.csv"
    ru_path = base_dir / "requisitos_unicos.csv"
    moscow_path = base_dir / "moscow.csv"
    kano_path = base_dir / "kano.csv"

    filas_rc, err_rc = leer_csv(rc_path)
    filas_ru, err_ru = leer_csv(ru_path)
    filas_moscow, err_moscow = leer_csv(moscow_path)
    filas_kano, err_kano = leer_csv(kano_path)

    errores.extend(err_rc)
    errores.extend(err_ru)
    errores.extend(err_moscow)
    errores.extend(err_kano)

    if err_rc or err_ru or err_moscow or err_kano:
        return False, errores

    # 5. RC existentes en requisitos_crudos.csv
    ids_rc: set[str] = set()
    for fila in filas_rc:
        rc_id = fila.get("ID", "") or fila.get("id", "")
        if not rc_id:
            errores.append(f"requisitos_crudos.csv fila {fila['_fila']}: falta ID de requisito crudo.")
        elif rc_id in ids_rc:
            errores.append(f"requisitos_crudos.csv fila {fila['_fila']}: ID duplicado '{rc_id}'.")
        else:
            ids_rc.add(rc_id)

    # Validar requisitos_unicos.csv
    ids_ru: list[str] = []
    for fila in filas_ru:
        num = fila["_fila"]
        ru_id = fila.get("id", "")
        enunciado = fila.get("enunciado", "")
        tipo = fila.get("tipo", "")
        subcat = fila.get("subcategoria_iso25010", "")
        fuente = fila.get("fuente", "")

        if not ru_id:
            errores.append(f"requisitos_unicos.csv fila {num}: falta 'id'.")
        else:
            ids_ru.append(ru_id)

        if not enunciado:
            errores.append(f"requisitos_unicos.csv fila {num} ({ru_id}): falta 'enunciado'.")

        # 7. Categorías válidas (tipo FR/NFR/R/D) y regla ISO/IEC 25010 solo en NFR
        if tipo not in VALID_TIPOS:
            errores.append(
                f"requisitos_unicos.csv fila {num} ({ru_id}): 'tipo' inválido '{tipo}'. "
                f"Permitidos: {sorted(VALID_TIPOS)}."
            )
        if tipo == "NFR" and not subcat:
            errores.append(
                f"requisitos_unicos.csv fila {num} ({ru_id}): requisito NFR sin 'subcategoria_iso25010'."
            )
        if tipo != "NFR" and subcat:
            errores.append(
                f"requisitos_unicos.csv fila {num} ({ru_id}): 'subcategoria_iso25010' ('{subcat}') "
                f"solo debe asignarse a requisitos de tipo NFR, no a '{tipo}'."
            )

        # 4. Fuente registrada y 5/8. Trazabilidad hacia al menos un RC existente
        if not fuente:
            errores.append(f"requisitos_unicos.csv fila {num} ({ru_id}): falta 'fuente'.")
        else:
            refs_rc = re.findall(r"\bRC-\d+\b", fuente)
            if not refs_rc:
                errores.append(
                    f"requisitos_unicos.csv fila {num} ({ru_id}): no se registra ningún identificador RC válido en 'fuente' ('{fuente}')."
                )
            else:
                for ref in refs_rc:
                    if ref not in ids_rc:
                        errores.append(
                            f"requisitos_unicos.csv fila {num} ({ru_id}): referencia a '{ref}' inexistente en requisitos_crudos.csv."
                        )

    # 6. Sin identificadores duplicados en RU
    duplicados_ru = [k for k, v in Counter(ids_ru).items() if v > 1]
    if duplicados_ru:
        errores.append(f"requisitos_unicos.csv: identificadores RU duplicados: {duplicados_ru}.")

    set_ru = set(ids_ru)

    # 3. Al menos 20 requisitos únicos
    if len(ids_ru) < 20:
        errores.append(
            f"requisitos_unicos.csv: se encontraron {len(ids_ru)} requisitos únicos; se requieren al menos 20."
        )

    # Validar moscow.csv
    ids_moscow: list[str] = []
    categorias_moscow_vistas: set[str] = set()
    for fila in filas_moscow:
        num = fila["_fila"]
        m_id = fila.get("id", "")
        cat = fila.get("categoría", "")
        razon = fila.get("razón", "")

        if not m_id:
            errores.append(f"moscow.csv fila {num}: falta 'id'.")
        else:
            ids_moscow.append(m_id)

        if cat not in VALID_MOSCOW:
            errores.append(
                f"moscow.csv fila {num} ({m_id}): categoría MoSCoW inválida '{cat}'. "
                f"Permitidas: {sorted(VALID_MOSCOW)}."
            )
        else:
            categorias_moscow_vistas.add(cat)

        if not razon:
            errores.append(f"moscow.csv fila {num} ({m_id}): falta 'razón' de justificación.")

    duplicados_moscow = [k for k, v in Counter(ids_moscow).items() if v > 1]
    if duplicados_moscow:
        errores.append(f"moscow.csv: identificadores duplicados: {duplicados_moscow}.")

    set_moscow = set(ids_moscow)

    # 1. Coincidencia de identificadores entre requisitos_unicos.csv y moscow.csv
    if set_ru != set_moscow:
        faltan = sorted(set_ru - set_moscow)
        sobran = sorted(set_moscow - set_ru)
        if faltan:
            errores.append(f"moscow.csv: faltan identificadores presentes en requisitos_unicos.csv: {faltan}.")
        if sobran:
            errores.append(f"moscow.csv: hay identificadores no presentes en requisitos_unicos.csv: {sobran}.")

    if "Must" not in categorias_moscow_vistas:
        errores.append("moscow.csv: debe existir al menos una clasificación 'Must'.")
    if "Won't" not in categorias_moscow_vistas:
        errores.append("moscow.csv: debe existir al menos una clasificación 'Won't'.")

    # Validar kano.csv
    ids_kano: list[str] = []
    for fila in filas_kano:
        num = fila["_fila"]
        k_id = fila.get("id", "")
        p_func = fila.get("pregunta_funcional", "")
        p_disf = fila.get("pregunta_disfuncional", "")
        cat_raw = fila.get("categoria_resultante", "")
        fuente_hip = fila.get("fuente_o_hipotesis", "")

        if not k_id:
            errores.append(f"kano.csv fila {num}: falta 'id'.")
        else:
            ids_kano.append(k_id)

        if not p_func:
            errores.append(f"kano.csv fila {num} ({k_id}): falta 'pregunta_funcional'.")
        if not p_disf:
            errores.append(f"kano.csv fila {num} ({k_id}): falta 'pregunta_disfuncional'.")

        cat_norm = normalizar_categoria_kano(cat_raw)
        if not cat_norm or cat_norm not in VALID_KANO_BASE:
            errores.append(
                f"kano.csv fila {num} ({k_id}): categoría Kano inválida o ausente '{cat_raw}'."
            )
        if not fuente_hip:
            errores.append(f"kano.csv fila {num} ({k_id}): falta 'fuente_o_hipotesis'.")

    duplicados_kano = [k for k, v in Counter(ids_kano).items() if v > 1]
    if duplicados_kano:
        errores.append(f"kano.csv: identificadores duplicados: {duplicados_kano}.")

    set_kano = set(ids_kano)

    # 2. Coincidencia de identificadores entre requisitos_unicos.csv y kano.csv
    if set_ru != set_kano:
        faltan_k = sorted(set_ru - set_kano)
        sobran_k = sorted(set_kano - set_ru)
        if faltan_k:
            errores.append(f"kano.csv: faltan identificadores presentes en requisitos_unicos.csv: {faltan_k}.")
        if sobran_k:
            errores.append(f"kano.csv: hay identificadores no presentes en requisitos_unicos.csv: {sobran_k}.")

    return len(errores) == 0, errores


def main() -> int:
    base_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
    ok, errores = verificar(base_dir)
    if ok:
        print("VERIFICACIÓN CORRECTA: todas las comprobaciones de consistencia pasaron.")
        return 0
    print("VERIFICACIÓN CON ERRORES: se encontraron los siguientes problemas:")
    for idx, err in enumerate(errores, start=1):
        print(f"  {idx}. {err}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
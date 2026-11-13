LEVEL_NAMES = ("Fácil", "Médio", "Difícil")


def level_name(phase_index: int) -> str:
    if 0 <= phase_index < len(LEVEL_NAMES):
        return LEVEL_NAMES[phase_index]
    return f"Nível {phase_index + 1}"

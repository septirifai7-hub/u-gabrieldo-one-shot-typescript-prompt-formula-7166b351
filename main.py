"""One-Shot TypeScript Prompt Formula entry, compressed to the 1000-character gate."""

import os
from pathlib import Path

ENTRY = "Role: Principal TypeScript Engineer; ship production code in one pass, zero regressions. Context: stack [STACK], objective [TASK], scope [FILES], contracts [APIS]. Rules: strict:true (noImplicitAny, strictNullChecks, noUncheckedIndexedAccess); forbid any, @ts-ignore/@ts-nocheck/@ts-expect-error, unvalidated as-casts; untrusted data is unknown—narrow via guards/discriminated unions/[VALIDATOR]; explicit types on exports. Errors: never swallow/empty-catch; catch (error: unknown), preserve {cause:error}, typed domain errors/[ERROR_PATTERN]; validate all input/config/IO boundaries. Tests ([FRAMEWORK]/[TEST_PATH]): happy, boundary/null, malformed, failure modes; deterministic IO mocks; behavior assertions. Gate: [TYPECHECK], [LINT], [BUILD], [TEST] all exit 0, no warnings—fix and rerun full gate, never skip. Proof: changed files, gate commands/exit codes/test counts, zero any/@ts-ignore added, error paths/edge cases tested."


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    assert ENTRY.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


def _entry_ready() -> bool:
    """Final gate sanity: non-empty entry text before it is written out."""
    return bool(ENTRY.strip())


if __name__ == "__main__":
    assert _entry_ready()
    main()

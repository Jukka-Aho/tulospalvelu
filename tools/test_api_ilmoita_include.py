#!/usr/bin/env python3
"""ViestiWin must not see the 3-arg HK ApiIlmoitaTapahtuma (bcc32 E2227)."""
import os
import subprocess
import sys
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CBHK = os.path.join(ROOT, "TPsource", "V52", "cbHk")
VWIN = os.path.join(ROOT, "TPsource", "V52", "ViestiWin")
RAD = os.path.join(ROOT, "TPsource", "V52", "RADStudio10")


def read(path):
    return open(path, encoding="utf-8", errors="replace").read()


def test_headers():
    integ = read(os.path.join(CBHK, "ApiIntegration.h"))
    integ_cpp = read(os.path.join(CBHK, "ApiIntegration.cpp"))
    hk = read(os.path.join(CBHK, "ApiHkIntegration.h"))
    vi = read(os.path.join(VWIN, "ApiVIntegration.h"))
    hk_saike = read(os.path.join(CBHK, "ApiSaike.h"))
    vi_saike = read(os.path.join(VWIN, "ApiSaikeV.h"))
    vi_cpp = read(os.path.join(VWIN, "ApiSaike.cpp"))
    cbproj = read(os.path.join(RAD, "ViestiWin.cbproj"))
    hkproj = read(os.path.join(RAD, "HkKisaWin.cbproj"))

    assert '#include "ApiSaike.h"' not in integ
    assert "class TApiSaike;" in integ
    assert "ApiSaikeV.h" in integ
    assert '#include "ApiSaike.h"' in integ_cpp
    assert '#include "ApiSaike.h"' in hk
    assert '#include "ApiSaikeV.h"' in vi
    assert '#include "ApiSaike.h"' not in vi
    assert '#include "ApiSaikeV.h"' in vi_cpp
    assert "ApiSaikeV.h" in cbproj
    assert "JAHONLINE_API" in cbproj
    assert "JAHONLINE_API" in hkproj

    assert "#ifndef ApiSaikeHkH" in hk_saike
    assert "#ifndef ApiSaikeViestiH" in vi_saike
    assert "#ifndef ApiSaikeH\n" not in hk_saike
    assert "#ifndef ApiSaikeH\n" not in vi_saike

    assert "void ApiIlmoitaTapahtuma(int kilpno, int piste, int aikaSec);" in hk_saike
    assert "void ApiIlmoitaTapahtuma(int kilpno, int osuus, int piste, int aikaSec);" in vi_saike
    assert "void ApiPaivitaOsanottajaNakyma(void);" in vi_saike
    assert "void ApiPaivitaOsanottajaNakyma(void)" in vi_cpp
    assert "FormJoukkueet" in vi_cpp
    assert "ApiViestiSeura" in vi_cpp
    assert "kilp.Seura(st, LSEURA)" in vi_cpp
    assert "ApiJsonString(UnicodeString(kilp.seura))" not in vi_cpp
    assert "ApiJsonString(kilp.seura)" not in vi_cpp
    assert "ApiIlmoitaTapahtuma(kilpno, osuus, piste, aikaSec)" in vi
    assert "ApiIlmoitaTapahtuma(kilpno, piste, aikaSec)" in hk
    assert "ekaMaaliRatkaisee" in read(os.path.join(ROOT, "TPsource", "V52", "Juk", "VDef.h"))
    print("ok headers")


def test_crlf():
    raw = open(os.path.join(VWIN, "ApiVIntegration.h"), "rb").read()
    assert b"\r\n" in raw
    assert raw.count(b"\n") == raw.count(b"\r\n")
    print("ok crlf")


def compile_snippet(include_first, include_second, call, expect_ok):
    """Same-name headers + shared guard: first include wins."""
    d = tempfile.mkdtemp(prefix="api_ilmoita_")
    open(os.path.join(d, "hk.h"), "w").write(
        "#ifndef ApiSaikeH\n#define ApiSaikeH\n"
        "void ApiIlmoitaTapahtuma(int, int, int);\n#endif\n"
    )
    open(os.path.join(d, "vi.h"), "w").write(
        "#ifndef ApiSaikeH\n#define ApiSaikeH\n"
        "void ApiIlmoitaTapahtuma(int, int, int, int);\n#endif\n"
    )
    src = os.path.join(d, "call.cpp")
    open(src, "w").write(
        '#include "%s"\n#include "%s"\nvoid f() { %s }\n'
        % (include_first, include_second, call)
    )
    r = subprocess.run(
        ["g++", "-fsyntax-only", "-x", "c++", src],
        cwd=d, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )
    ok = r.returncode == 0
    if ok != expect_ok:
        raise AssertionError(
            "compile %s then %s expected_ok=%s got %s\n%s"
            % (include_first, include_second, expect_ok, ok,
               r.stderr.decode("utf-8", "replace"))
        )


def test_include_order_compile():
    four = "ApiIlmoitaTapahtuma(1, 2, 3, 4);"
    three = "ApiIlmoitaTapahtuma(1, 2, 3);"
    compile_snippet("hk.h", "vi.h", four, False)
    compile_snippet("hk.h", "vi.h", three, True)
    compile_snippet("vi.h", "hk.h", four, True)
    print("ok include order compile")


def test_unique_names_compile():
    """Renamed Viesti header + unique guards: 4-arg call works even if HK was first."""
    d = tempfile.mkdtemp(prefix="api_ilmoita_v_")
    open(os.path.join(d, "ApiSaike.h"), "w").write(
        "#ifndef ApiSaikeHkH\n#define ApiSaikeHkH\n"
        "void ApiIlmoitaTapahtuma(int, int, int);\n#endif\n"
    )
    open(os.path.join(d, "ApiSaikeV.h"), "w").write(
        "#ifndef ApiSaikeViestiH\n#define ApiSaikeViestiH\n"
        "void ApiIlmoitaTapahtuma(int, int, int, int);\n#endif\n"
    )
    src = os.path.join(d, "call.cpp")
    open(src, "w").write(
        '#include "ApiSaike.h"\n#include "ApiSaikeV.h"\n'
        "void f() { ApiIlmoitaTapahtuma(1, 2, 3, 4); }\n"
    )
    r = subprocess.run(
        ["g++", "-fsyntax-only", "-x", "c++", src],
        cwd=d, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )
    if r.returncode != 0:
        raise AssertionError(r.stderr.decode("utf-8", "replace"))
    print("ok unique names compile")


def test_numerot_selaimesta():
    hk = read(os.path.join(CBHK, "ApiSaike.cpp"))
    vi = read(os.path.join(VWIN, "ApiSaike.cpp"))
    hdr = read(os.path.join(CBHK, "ApiYhteydet.h"))
    assert "numerotSelaimesta" in hdr
    assert 'tyyppi":"leima"' in hk.replace('\\"', '"')
    assert 'tyyppi":"leima"' in vi.replace('\\"', '"')
    assert "if (comfl)" in read(os.path.join(CBHK, "..", "Hk", "HkDat.cpp")).replace("\r", "")
    print("ok numerot selaimesta")


def main():
    test_headers()
    test_crlf()
    test_numerot_selaimesta()
    test_include_order_compile()
    test_unique_names_compile()
    print("all ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Tests for the OS CRUD layer (abstract_crud, registry, handlers)."""

from __future__ import annotations

import json
import pickle
from pathlib import Path

import pytest

from pythonpatterndesign.patterns.os import (
    AbstractCRUD,
    CRUDRegistry,
    HTMLCrud,
    JSONCrud,
    PKLCrud,
    TXTCrud,
    default_registry,
)


# --------------------------------------------------------------------------- #
# Abstract base class contract
# --------------------------------------------------------------------------- #
class TestAbstractCRUDContract:
    def test_cannot_instantiate_abstract(self) -> None:
        with pytest.raises(TypeError):
            AbstractCRUD()  # type: ignore[abstract]

    def test_subclass_must_implement_do_read(self) -> None:
        class Incomplete(AbstractCRUD):
            extensions = (".x",)

            def _do_write(self, path: Path, data: object) -> None:
                pass

        with pytest.raises(TypeError):
            Incomplete()  # type: ignore[abstract]

    def test_supports(self) -> None:
        h = JSONCrud()
        assert h.supports("a.json") is True
        assert h.supports("A.JSON") is True
        assert h.supports("a.txt") is False


# --------------------------------------------------------------------------- #
# Error paths on the public API
# --------------------------------------------------------------------------- #
class TestPublicAPIErrors:
    def test_read_missing_raises(self, tmp_path: Path) -> None:
        h = JSONCrud()
        with pytest.raises(FileNotFoundError):
            h.read(tmp_path / "nope.json")

    def test_update_missing_raises(self, tmp_path: Path) -> None:
        h = JSONCrud()
        with pytest.raises(FileNotFoundError):
            h.update(tmp_path / "nope.json", {"a": 1})

    def test_create_existing_raises(self, tmp_path: Path) -> None:
        h = JSONCrud()
        p = tmp_path / "dup.json"
        p.write_text("{}", encoding="utf-8")
        with pytest.raises(FileExistsError):
            h.create(p, {"a": 1})

    def test_wrong_extension_raises(self, tmp_path: Path) -> None:
        h = JSONCrud()
        with pytest.raises(ValueError):
            h.read(tmp_path / "a.txt")

    def test_delete_missing_returns_false(self, tmp_path: Path) -> None:
        h = JSONCrud()
        assert h.delete(tmp_path / "ghost.json") is False


# --------------------------------------------------------------------------- #
# Per-handler roundtrips
# --------------------------------------------------------------------------- #
class TestHandlerRoundtrips:
    def test_json_roundtrip(self, tmp_path: Path) -> None:
        h = JSONCrud()
        p = tmp_path / "d.json"
        data = {"name": "تست", "nums": [1, 2, 3]}
        h.create(p, data)
        assert h.read(p) == data
        h.update(p, {"name": "updated"})
        assert h.read(p) == {"name": "updated"}
        assert h.delete(p) is True
        assert not p.exists()

    def test_txt_roundtrip(self, tmp_path: Path) -> None:
        h = TXTCrud()
        p = tmp_path / "n.txt"
        h.create(p, "سلام\nدنیا")
        assert h.read(p) == "سلام\nدنیا"
        h.update(p, "خط جدید")
        assert h.read(p) == "خط جدید"

    def test_pkl_roundtrip(self, tmp_path: Path) -> None:
        h = PKLCrud()
        p = tmp_path / "m.pkl"
        data = {"weights": [0.1, 0.2], "bias": 0.5}
        h.create(p, data)
        assert h.read(p) == data
        # verify it is a real pickle on disk
        with p.open("rb") as f:
            assert pickle.load(f) == data

    def test_html_roundtrip(self, tmp_path: Path) -> None:
        h = HTMLCrud()
        p = tmp_path / "page.html"
        h.create(p, "<h1>سلام</h1>")
        assert h.read(p) == "<h1>سلام</h1>"

    def test_upsert_creates_then_updates(self, tmp_path: Path) -> None:
        h = JSONCrud()
        p = tmp_path / "u.json"
        h.upsert(p, {"v": 1})
        assert h.read(p) == {"v": 1}
        h.upsert(p, {"v": 2})
        assert h.read(p) == {"v": 2}

    def test_create_creates_parent_dirs(self, tmp_path: Path) -> None:
        h = JSONCrud()
        p = tmp_path / "a" / "b" / "c" / "deep.json"
        h.create(p, {"ok": True})
        assert p.exists()
        assert h.read(p) == {"ok": True}


# --------------------------------------------------------------------------- #
# Registry
# --------------------------------------------------------------------------- #
class TestRegistry:
    def test_default_registry_has_all_handlers(self) -> None:
        r = default_registry()
        for ext in (".json", ".txt", ".md", ".pkl", ".html"):
            assert isinstance(r.for_path(f"x{ext}"), AbstractCRUD)

    def test_unknown_extension_raises(self) -> None:
        with pytest.raises(ValueError):
            default_registry().for_path("x.xml")

    def test_supported_extensions(self) -> None:
        exts = default_registry().supported_extensions()
        assert ".json" in exts
        assert ".pkl" in exts
        assert ".html" in exts

    def test_case_insensitive_lookup(self) -> None:
        r = default_registry()
        assert isinstance(r.for_path("X.JSON"), JSONCrud)

    def test_custom_registration(self) -> None:
        r = CRUDRegistry()
        r.register(JSONCrud())
        assert isinstance(r.for_path("a.json"), JSONCrud)
        with pytest.raises(ValueError):
            r.for_path("a.txt")

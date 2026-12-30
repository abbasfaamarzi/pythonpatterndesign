"""Tests for OS design patterns."""

from pathlib import Path

import pytest

from pythonpatterndesign.patterns.os import (
    CallbackObserver,
    CommandHistory,
    CopyCommand,
    FileProxy,
    FileSubject,
    ListCursor,
    MoveCommand,
    OSFacade,
    PathAdapter,
    PathBuilder,
    PosixPathStrategy,
    WindowsPathStrategy,
    get_default_strategy,
    iter_files,
)


class TestCursor:
    def test_iteration(self):
        c = ListCursor([1, 2, 3])
        assert list(c) == [1, 2, 3]

    def test_reset(self):
        c = ListCursor([1, 2, 3])
        assert c.next() == 1
        c.reset()
        assert c.next() == 1

    def test_exhausted(self):
        c = ListCursor([])
        assert c.has_next() is False
        assert c.next() is None


class TestFacade:
    def test_cwd_returns_path(self):
        assert isinstance(OSFacade.cwd(), Path)

    def test_exists(self, tmp_path):
        f = tmp_path / "x.txt"
        f.write_text("hi")
        assert OSFacade.exists(f) is True
        assert OSFacade.exists(tmp_path / "missing") is False


class TestStrategy:
    def test_posix(self):
        s = PosixPathStrategy()
        assert s.sep() == "/"
        assert s.join("a", "b") == "a/b"
        assert s.split("a/b/c") == ["a", "b", "c"]

    def test_windows(self):
        s = WindowsPathStrategy()
        assert s.sep() == "\\"
        assert s.join("a", "b") == "a\\b"

    def test_default(self):
        assert isinstance(
            get_default_strategy(), (PosixPathStrategy, WindowsPathStrategy)
        )


class TestAdapter:
    def test_file(self, tmp_path):
        f = tmp_path / "a.txt"
        f.write_text("x")
        a = PathAdapter(str(f))
        assert a.exists() is True
        assert a.is_dir() is False
        assert a.name() == "a.txt"

    def test_children(self, tmp_path):
        (tmp_path / "x.txt").write_text("x")
        (tmp_path / "y.txt").write_text("y")
        a = PathAdapter(str(tmp_path))
        assert a.is_dir() is True
        assert len(a.children()) == 2


class TestProxy:
    def test_read(self, tmp_path):
        f = tmp_path / "x.txt"
        f.write_text("hello")
        p = FileProxy(f, read_only=True)
        assert p.exists() is True
        assert p.read_text() == "hello"

    def test_write_denied(self, tmp_path):
        f = tmp_path / "x.txt"
        f.write_text("hello")
        p = FileProxy(f, read_only=True)
        with pytest.raises(PermissionError):
            p.write_text("nope")

    def test_write_allowed(self, tmp_path):
        f = tmp_path / "x.txt"
        p = FileProxy(f, read_only=False)
        p.write_text("new")
        assert f.read_text() == "new"


class TestObserver:
    def test_notify(self):
        events = []
        subject = FileSubject()
        subject.attach(CallbackObserver(lambda p, e: events.append((str(p), e))))
        subject.notify(Path("a.txt"), "created")
        assert events == [("a.txt", "created")]

    def test_detach(self):
        events = []
        subject = FileSubject()
        obs = CallbackObserver(lambda p, e: events.append(e))
        subject.attach(obs)
        subject.detach(obs)
        subject.notify(Path("a.txt"), "x")
        assert events == []


class TestCommand:
    def test_copy_and_undo(self, tmp_path):
        src = tmp_path / "a.txt"
        src.write_text("hello")
        dst = tmp_path / "b.txt"
        h = CommandHistory()
        h.run(CopyCommand(src, dst))
        assert dst.exists()
        h.undo_last()
        assert not dst.exists()

    def test_move_and_undo(self, tmp_path):
        src = tmp_path / "a.txt"
        src.write_text("hello")
        dst = tmp_path / "b.txt"
        h = CommandHistory()
        h.run(MoveCommand(src, dst))
        assert not src.exists()
        assert dst.exists()
        h.undo_last()
        assert src.exists()
        assert not dst.exists()


class TestIterator:
    def test_non_recursive(self, tmp_path):
        (tmp_path / "a.txt").write_text("x")
        (tmp_path / "b.txt").write_text("y")
        (tmp_path / "sub").mkdir()
        (tmp_path / "sub" / "c.txt").write_text("z")
        names = [p.name for p in iter_files(tmp_path)]
        assert names == ["a.txt", "b.txt"]

    def test_recursive(self, tmp_path):
        (tmp_path / "a.txt").write_text("x")
        (tmp_path / "sub").mkdir()
        (tmp_path / "sub" / "c.txt").write_text("z")
        names = [p.name for p in iter_files(tmp_path, recursive=True)]
        assert names == ["a.txt", "c.txt"]

    def test_missing_root(self, tmp_path):
        assert list(iter_files(tmp_path / "nope")) == []


class TestBuilder:
    def test_join(self):
        p = PathBuilder("root").join("a", "b").build()
        assert p == Path("root") / "a" / "b"

    def test_suffix_no_dot(self):
        p = PathBuilder("root").join("file").with_suffix("txt").build()
        assert p.name == "file.txt"

    def test_suffix_with_dot(self):
        p = PathBuilder("root").join("file").with_suffix(".txt").build()
        assert p.name == "file.txt"

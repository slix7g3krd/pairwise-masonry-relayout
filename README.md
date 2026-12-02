# pairwise-masonry-relayout

## 领域

应用开发

## 主题

瀑布流布局重排

## 说明

高度按真实尺寸、插入按最短列、重排按位置保持。

## 目录

- `web/__init__.py`
- `web/masonry.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_masonry.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。

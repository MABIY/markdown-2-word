> Pandoc 本身是用 Haskell 编译的独立二进制程序，而不是一个纯 Python 库，因此：
> 它 没有官方的 pip install pandoc 包（即没有纯 Python 版的 Pandoc 实现）；
> 所以在使用 pypandoc 时，pypandoc 只是 Pandoc 的 Python 封装器 / 调用器，本体依然需要你系统里有可执行的 pandoc 程序。
```shell
sudo apt update && sudo apt install pandoc -y
```
from pythonforandroid.recipe import PythonRecipe


class MpmathRecipe(PythonRecipe):
    version = '1.3.0'
    url = 'https://github.com/mpmath/mpmath/archive/refs/tags/{version}.tar.gz'
    depends = ['python3']
    install_in_hostpython = True


recipe = MpmathRecipe()

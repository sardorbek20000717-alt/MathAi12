from pythonforandroid.recipe import PythonRecipe

class MpmathRecipe(PythonRecipe):
    name = 'mpmath'
    version = '1.3.0'
    url = 'https://files.pythonhosted.org/packages/source/m/mpmath/mpmath-{version}.tar.gz'
    depends = ['python3']
    call_hostpython_via_targetpython = False
    install_in_hostpython = False
    install_in_targetpython = True

recipe = MpmathRecipe()

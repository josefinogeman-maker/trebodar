import inspect,josefin_mobler as M
def lett():
    """Lettere landskap til 3D-turen: færre og større barnåler, grovere terreng langt unna."""
    a=inspect.getsource(M.furu).replace('range(260)','range(42)').replace('*h*.03;','*h*.062;').replace('*h*.008','*h*.021'); b=inspect.getsource(M.landskap).replace('np.linspace(-38,50,150)','np.linspace(-38,50,64)').replace(',30)',',14)')
    assert 'range(42)' in a and '64)' in b
    exec(a+'\n'+b,M.__dict__); M.landskap()

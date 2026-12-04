class Sphere(object):
    def __init__(self, radius, mass):
        self._radius = radius
        self._mass = mass
    
    def get_radius(self):
        return self._radius
    
    def get_mass(self):
        return self._mass
    
    def get_volume(self):
        import math
        return 4 * math.pi * (self._radius**3) / 3
    
    def get_surface_area(self):
        import math
        return 4 * math.pi * (self._radius**2)
    
    def get_density(self):
        return self._mass / self.get_volume()

  
def test_building_spheres():
    import pytest
    ball = Sphere(2,50)

    assert ball.get_radius() == pytest.approx(2, 1e-5)
    assert ball.get_mass() == pytest.approx(50, 1e-5)
    assert ball.get_volume() == pytest.approx( 33.51032, 1e-5)
    assert ball.get_surface_area() == pytest.approx(50.26548, 1e-5)
    assert ball.get_density() == pytest.approx(1.49208, 1e-5)
    
import gdsfactory as gf
from gdsfactory.generic_tech import get_generic_pdk

get_generic_pdk().activate()

layer2_params = {
    "n_periods": 25,
    "period": 0.35,
    "fill_factor": 0.5,
    "taper_length": 24.0,
    "taper_angle": 27.0,
    "wavelength": 0.532,
    "fiber_angle": 15.0,
    "polarization": "te",
    "width": 0.5,
}

layer1_params = layer2_params.copy()
layer1_params["taper_length"] = (
    layer2_params["taper_length"]
    + layer2_params["period"] * layer2_params["n_periods"]
)

layer3_params = layer1_params.copy()

component = gf.Component("three_uniform_grating_couplers")

layer1_grating = gf.components.grating_coupler_elliptical_uniform(
    n_periods=1,
    period=layer1_params["period"],
    fill_factor=1,
    taper_length=layer1_params["taper_length"],
    taper_angle=layer1_params["taper_angle"],
    wavelength=layer1_params["wavelength"],
    fiber_angle=layer1_params["fiber_angle"],
    polarization=layer1_params["polarization"],
    layer_slab=None,
    cross_section=gf.cross_section.strip(
        width=layer1_params["width"],
        layer=(1, 0),
    ),
)

layer2_grating = gf.components.grating_coupler_elliptical_uniform(
    n_periods=layer2_params["n_periods"],
    period=layer2_params["period"],
    fill_factor=layer2_params["fill_factor"],
    taper_length=layer2_params["taper_length"],
    taper_angle=layer2_params["taper_angle"],
    wavelength=layer2_params["wavelength"],
    fiber_angle=layer2_params["fiber_angle"],
    polarization=layer2_params["polarization"],
    layer_slab=None,
    cross_section=gf.cross_section.strip(
        width=layer2_params["width"],
        layer=(2, 0),
    ),
)

layer3_grating = gf.components.grating_coupler_elliptical_uniform(
    n_periods=1,
    period=layer3_params["period"],
    fill_factor=1,
    taper_length=layer3_params["taper_length"],
    taper_angle=layer3_params["taper_angle"],
    wavelength=layer3_params["wavelength"],
    fiber_angle=layer3_params["fiber_angle"],
    polarization=layer3_params["polarization"],
    layer_slab=None,
    cross_section=gf.cross_section.strip(
        width=layer3_params["width"],
        layer=(3, 0),
    ),
)

layer2_structure = gf.boolean(
    A=layer3_grating,
    B=layer2_grating,
    operation="-",
    layer=(2, 0),
    layer1=(3, 0),
    layer2=(2, 0),
)

component.add_ref(layer1_grating)
component.add_ref(layer2_structure)

component.show()

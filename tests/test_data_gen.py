from matcher import data_gen


def test_data_gen_same_seed():
    """
    Checks multiple generation using the same seed produces same results
    """
    seed = 76
    run1 = data_gen.generate_sample_data(seed)
    run2 = data_gen.generate_sample_data(seed)

    assert run1 == run2

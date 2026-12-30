import numpy as np
from collections import defaultdict

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    res = defaultdict()
    res['mean'] = np.mean(data)
    res['median'] = np.median(data)
    # retorna dos arrays, uno de los values y otro de las frquencias de cada uno, metemos a res el val[x] donde x es el valor mayor de cnt
    val, cnt = np.unique(data,return_counts=True)
    res['mode'] = val[np.argmax(cnt)]
    res['variance'] = np.var(data)
    res['standard_deviation'] = np.std(data)
    res['25th_percentile'] = np.percentile(data,25)
    res['50th_percentile'] = np.percentile(data,50)
    res['75th_percentile'] = np.percentile(data,75)
    res['interquartile_range'] = np.percentile(data,75) - np.percentile(data,25)

    return res
    
    
def histogram(points, bins):
    n = len(points)
    k = len(bins)
    counts = [0] * k

    bin_index = 0

    for point in points:
        while bin_index < k and point >= bins[bin_index][1]:
            bin_index += 1

        if bin_index < k:
            a, b = bins[bin_index]
            if a <= point < b:
                counts[bin_index] += 1

    densities = []
    for i, (a, b) in enumerate(bins):
        width = b - a
        density = counts[i] / (n * width)
        densities.append(density)

    return densities

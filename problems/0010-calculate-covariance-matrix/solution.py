def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    n_features = len(vectors)
    N = len(vectors[0])
    means = [sum(v) / N for v in vectors]
    cov = [[0.0]*n_features for _ in range(n_features)]

    for i in range(n_features):
        for j in range(i, n_features):
            total = sum(
                (vectors[i][k] - means[i]) * (vectors[j][k] - means[j])
                for k in range(N)
            )
            cov[i][j] = cov[j][i] = total / (N-1)
    return cov
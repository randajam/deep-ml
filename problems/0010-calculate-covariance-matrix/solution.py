def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    n_features = len(vectors)
    N = len(vectors[0])
    cov = [[0]*n_features for _ in range(n_features)]
    for i in range(n_features):
        i_mean = sum(vectors[i]) / N
        for j in range(n_features):
            j_mean = sum(vectors[j]) / N
            for k in range(N):
                cov[i][j] += (vectors[i][k] - i_mean) * (vectors[j][k] - j_mean)
            cov[i][j] /= N-1
    return cov
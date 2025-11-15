def multiply_one_iteration(N, M):
    """Multiply using one step (direct multiplication)."""
    return N * M

def multiply_n_iterations(N, M):
    """Multiply using repeated addition (N iterations)."""
    result = 0
    for _ in range(N):
        result += M
    return result

# Example usage
N = 5
M = 3

print(f"Multiplying {N} and {M} using one iteration: {multiply_one_iteration(N, M)}")
print(f"Multiplying {N} and {M} using N iterations: {multiply_n_iterations(N, M)}")
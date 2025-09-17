p = 4554546    # عدد اول
g = 8545645121     # generator

a = 83048044641561     # کلاینت
b = 5400145414    # سرور
A = pow(g, a, p)  
B = pow(g, b, p)  
print("Public values sent on network:")
print("A (from client) =", A)
print("B (from server) =", B)

# محاسبه کلید مشترک
key_client = pow(B, a, p)
key_server = pow(A, b, p)

print("\nShared secret key:")
print("Client key =", key_client)
print("Server key =", key_server)

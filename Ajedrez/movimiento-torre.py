# raw_input = input()
# t = int(raw_input)
# for _ in range(t):
#     n = int(raw_input)
#     v = list()
#     for i in range(2*n):
#         v.append(int(raw_input))
#     r = 0
#     for i in range(n):
#         r ^= abs(v[i+n]-v[i])-1
#     if r == 0:
#         print('player-1')
#     else:
#         print('player-2')

T = int(input())
for _ in range(T):
    N = int(input())
    player1 = [int(input())-1 for _ in range(N)]
    player2 = [int(input())-1 for _ in range(N)]
    
    nim_sum = 0
    for i in range(N):
        d = abs(player1[i] - player2[i])
        nim_sum ^= (d - 1)
        
    print("player-2" if nim_sum != 0 else "player-1")
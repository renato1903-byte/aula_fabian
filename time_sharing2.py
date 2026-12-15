clock = int(input("Clock do processador (ms): "))
quantidade = int(input("Quantidade de jobs: "))

jobs = []
for i in range(quantidade):
    duracao = int(input(f"Duração do Job {i + 1} (ms): "))
    jobs.append(duracao)

tempo = 0

while sum(jobs) > 0:
    for i in range(quantidade):
        if jobs[i] > 0:
            usado = min(clock, jobs[i])
            jobs[i] -= usado
            tempo += usado

            if jobs[i] > 0:
                print(f"Job {i + 1}: executou {usado} ms, faltam {jobs[i]} ms")
            else:
                print(f"Job {i + 1}: executou {usado} ms e FINALIZOU")

print(f"Tempo total: {tempo} ms")
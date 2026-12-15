clock = int(input("Clock do processador (ms): "))
job1 = int(input("Duração do Job 1 (ms): "))
job2 = int(input("Duração do Job 2 (ms): "))

if clock <= 0 or job1 <= 0 or job2 <= 0:
    print("Digite apenas valores maiores que zero.")
else:
    jobs = {"Job 1": job1, "Job 2": job2}
    tempo_total = 0
    ciclo = 1

    while jobs["Job 1"] > 0 or jobs["Job 2"] > 0:
        print(f"\n--- Ciclo {ciclo} ---")

        for nome in jobs:
            if jobs[nome] > 0:
                executado = min(clock, jobs[nome])
                jobs[nome] -= executado
                tempo_total += executado

                print(f"{nome} executou {executado} ms | restam {jobs[nome]} ms")

                if jobs[nome] == 0:
                    print(f"{nome} finalizado!")

        ciclo += 1

    print(f"\nTempo total de processamento: {tempo_total} ms")
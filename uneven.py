import multiprocessing
import time

def process_log_task(bucket_name, logs):
    core_name = multiprocessing.current_process().name
    num_logs = len(logs)
    
    print(f"[{core_name}] Menerima {bucket_name} dengan beban {num_logs} baris log...")
    
    start_time = time.time()
    for _ in logs:
        time.sleep(0.01) 
    
    duration = time.time() - start_time
    print(f"[{core_name}] {bucket_name} SELESAI. Durasi: {duration:.2f}s")
    return duration

if __name__ == "__main__":
    print("Nama   : Hafidz Al Ghazali")
    print("NRP    : 152024046")
    print("Kelas  : CC")
    print("=" * 55)

    uneven_loads = [400, 100, 50, 10] 
    bucket_names = ["Bucket_A", "Bucket_B", "Bucket_C", "Bucket_D"]
    
    total_data = sum(uneven_loads)
    num_cores = 4
    ideal_load = total_data // num_cores

    print(f"--- ANALISIS KOMPUTASI PARALEL: STATIC UNEVEN ---")
    print(f"Total Data : {total_data} baris log")
    print(f"Target Ideal Distribution: {ideal_load} baris per core")
    print(f"Kondisi Saat Ini (Uneven): {uneven_loads}\n")
    print("MEMULAI EKSEKUSI WORKER...")
    print("-" * 55)

    tasks = [(bucket_names[i], ["data"] * uneven_loads[i]) for i in range(num_cores)]
    
    global_start = time.time()

    with multiprocessing.Pool(processes=num_cores) as pool:
        durations = pool.starmap(process_log_task, tasks)

    global_end = time.time()
    total_time = global_end - global_start

    ideal_time_est = ideal_load * 0.01

    print("\n" + "="*55)
    print(f"HASIL AKHIR EKSEKUSI")
    print(f"Waktu Eksekusi Terlama (Total) : {total_time:.2f} detik")
    print(f"Ketimpangan Beban (Gap)        : {max(durations) - min(durations):.2f} detik")
    print("-" * 55)
    print(f"HASIL IDEAL DISTRIBUTION:")
    print(f"Kode mencapai titik 'Ideal' jika beban setiap bucket = {ideal_load} baris.")
    print(f"Estimasi Waktu Eksekusi Ideal  : {ideal_time_est:.2f} detik")
    print("="*55)
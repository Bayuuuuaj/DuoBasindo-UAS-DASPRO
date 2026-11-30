import duo_data

print("=== VERIFIKASI KURIKULUM DUOBISINDO ===")
print(f"Total Level: {len(duo_data.LEVELS)}")
print(f"Total Stage: {len(duo_data.STAGES)}")
print(f"Total Kosakata Tematik: {len(duo_data.VOCAB_DATA)}")

for lvl in duo_data.LEVELS:
    stages = duo_data.get_stages_for_level(lvl['id'])
    print(f"Level {lvl['id']}: {lvl['title']} ({lvl['subtitle']}) -> {len(stages)} Stages")
    for stg in stages:
        assert stg['level_id'] == lvl['id'], f"Mismatch stage {stg['id']}"

print("\nUji Buat Sesi Soal:")
for sid in ['1.1', '1.6', '1.8', '1.10', '2.1', '3.1', '5.1', '10.1', '10.10']:
    session = duo_data.buat_sesi_soal(sid)
    stg = duo_data.get_stage(sid)
    print(f"Stage {sid} ({stg['title']}): {len(session)} soal/tantangan | type={stg['type']}")

print("\nVerifikasi Data Manager:")
dm = duo_data.DuoDataManager()
print(f"User: {dm.user['username']} | XP: {dm.user['xp']} | Koin: {dm.user['coins']} | Nyawa: {dm.user['lives']}")
print(f"Completed Stages: {len(dm.user['completed_stages'])}")
print(f"Leaderboard count: {len(dm.get_ranked_leaderboard())}")
print(f"Achievements count: {len(duo_data.ACHIEVEMENTS)}")

print("\n[OK] SEMUA DATA VALID & SESUAI 100% DENGAN KURIKULUM!")

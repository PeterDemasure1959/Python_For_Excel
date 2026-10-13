from pathlib import Path
import shutil


# Map met de originele bestanden en map waarin de kopieën worden opgeslagen.
SOURCE_DIR = Path("/home/pdm/Downloads/koor28ste/Defintief Staf")
DESTINATION_DIR = SOURCE_DIR / "copies"


def main():
	# Stop direct met een duidelijke foutmelding als de bronmap niet bestaat.
	if not SOURCE_DIR.is_dir():
		raise FileNotFoundError(f"Source folder does not exist: {SOURCE_DIR}")

	# Maak de doelmap aan als die nog niet bestaat.
	DESTINATION_DIR.mkdir(exist_ok=True)
	planned_files = {}

	# Bepaal voor elk bestand de nieuwe naam: eerste twee tekens plus extensie.
	for source_file in SOURCE_DIR.iterdir():
		if source_file.is_file():
			new_name = f"{source_file.stem[:2]}{source_file.suffix}"
			planned_files.setdefault(new_name, []).append(source_file)

	# Sla namen over die bij meerdere bronbestanden hetzelfde zouden worden.
	for new_name, source_files in planned_files.items():
		if len(source_files) > 1:
			names = ", ".join(source_file.name for source_file in source_files)
			print(f"Skipped name collision for {new_name}: {names}")
			continue

		# Kopieer het bestand en behoud ook de oorspronkelijke bestandstijden.
		shutil.copy2(source_files[0], DESTINATION_DIR / new_name)
		print(f"Copied {source_files[0].name} -> {new_name}")


# Voer main alleen uit wanneer dit bestand rechtstreeks wordt gestart.
if __name__ == "__main__":
	main()

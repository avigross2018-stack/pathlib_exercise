from pathlib import Path
import shutil
# 1
# current = Path.cwd()
# # print(current)
# data_file = Path('files') / 'data.txt'
# print(data_file.absolute())
# home = Path.home()
# print(home)


# 2
# file_path = Path('data.txt')
# print(file_path)
# if file_path.exists():
#     print('the file exist')
# else:
#     file_path.touch()
#     print('new file created')


# 3
# path = Path('documents') / 'reports' / 'annual_report.pdf'
# print(path.name)
# print(path.stem)
# print(path.suffix)
# print(path.parent)
# print(path.parent.absolute())



# 4
# path = Path.cwd()
# info = {}
# for file in path.iterdir():
#     if file.suffix not in info:
#         info[file.suffix] = 1
#     else:
#         info[file.suffix] += 1
#     if file.suffix == '':
#         print(f'📁 {file.name}')
#     if file.suffix == '.txt':
#         print(f'🗒️ {file.name}')

# print(f'Folders = {info['']} \nText files = {info['.txt']}')


# 5
# folder = Path.cwd()
# txt = 0
# py = 0
# for file in folder.glob('*.txt'):
#     print('TXT ',file.name)
#     txt += 1
# for file in folder.glob('*.py'):
#     print('PY ',file.name)
#     py += 1
# print(f'Amount of: \nPY = {py} \nTXT = {txt}')



# 6
# path = Path('my_project')
# path.mkdir(exist_ok=True)
# Path(path / 'src').mkdir(exist_ok=True)
# Path(path / 'tests').mkdir(exist_ok=True)
# Path(path / 'docs').mkdir(exist_ok=True)
# Path(path / 'data').mkdir(exist_ok=True)
# file_path = path / 'README.md'
# file_path.touch()



# 7
# path = Path('Backup')
# files_path = path.resolve().parent.parent

# def backup_py_files(backup_path, files_location):
#     backup_path.mkdir(exist_ok=True)
#     for file in files_location.glob('*py'):
#         shutil.copy(file, backup_path)
#         print(file.name)

# backup_py_files(path, files_path)




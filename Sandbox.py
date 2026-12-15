import re
import os.path

start_regex = '^\d\. .*\((.*)\)'
block_label_f = '4. 4-Parameter fit based on Ratio (337 / 665 / 620)'
plate_name = 'File = C:\\Users\\FLIPR-TETRA\\Documents\\Molecular Devices\\ScreenWorks\\MyData0\\09122025_EAAT2 CHO Allosteric Library plus Dox Plate 1_n001.fmd'
regex_match = re.search(start_regex,block_label_f)

block_label = regex_match.group(1)                        
re_name = re.search('File = (.*).fmd', plate_name, re.I)
plate_n = 0
""" if re_name:
    plate_name = re_name.group(0)
plate_name_short = block_label + '-' + plate_name[:75-len(block_label)] + '.'

print(len(block_label), len(plate_name), len(plate_name_short), plate_name_short, regex_match.group(0) + "-" + plate_name_short)
 """
if re_name:
#       logger.info(re_prop.group(1), re_prop.group(2))
    try:
        lPlate_Id = os.path.basename(re_name.group(1))
    except:
        lPlate_Id = 'Plate ' + str(plate_n)

print(lPlate_Id)
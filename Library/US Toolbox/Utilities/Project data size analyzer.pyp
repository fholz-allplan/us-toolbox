<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="8" Text="Tab name">
            <Expander TextId="27" Text="Total project">
                <Node ID="fucxrseapfpvtvqqytssursauqbcebdv" />
            </Expander>
            <Expander TextId="6" Text="Backup files (.bak)">
                <Node ID="wrwpqruxtseqtqwyarcsyttsbpudtbfv" />
                <Node ID="tstyxafbxqrqttbexxsqxqdsywfqubbp" />
                <Node ID="pervbxpsdtwvtfepxeerebpsqacqxwap" />
                <Node ID="xfbxrpubwttutpqtyvrasupuaxufdwva" />
                <Node ID="ppvqdayatbextdutyexvspfwxvdxrppp" />
                <Node ID="wuwpdtfqdwqqtaybxufufewwarsbpvxs" />
            </Expander>
            <Expander TextId="23" Text="Misc files">
                <Node ID="fscdaspqbwdvtpexyvpyxfcryqdpuwar" />
                <Node ID="yqqcwyuuyduutvquyxqadxxduuyqarcd" />
            </Expander>
            <Expander TextId="7" Text="Drawing files (.ndw)">
                <Node ID="tvpftptrfywdtvwsbfapqccscadytpfv" />
            </Expander>
            <Expander TextId="17" Text="Largest drawing files">
                <Node ID="qvfxrttudtestqrrypxrfsqpdrwpvybw" />
            </Expander>
        </Tab>
    </PropertyPalette>
    <Script>
        <Name>NodeScript.py</Name>
        <Title>NodeScript</Title>
        <Version>2.0.0</Version>
        <VSPlacementPointInput>False</VSPlacementPointInput>
        <VSMultiPlacement>False</VSMultiPlacement>
        <Interactor>True</Interactor>
        <ReadLastInput>True</ReadLastInput>
        <SubElements>Project data size analyzer.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>wpeptxpdeyyctpxdbesqpvrvqvdtewry</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="String">*</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>fsxpvqpecxuutxauyvuqyescpptysaps</ID>
        <DefaultValues>
            <DefaultValue Name="Script">import os
import fnmatch
import NemAll_Python_AllplanSettings as AllplanSettings

def function_to_execute(input):
    prj_path = AllplanSettings.AllplanPaths.GetCurPrjPath()
    return total_files_size_in_mb(prj_path, input)


def total_files_size_in_mb(search_folder, file_name_filter):
    """
    Calculates total size in MB of files matching file_name_filter in search_folder and subfolders.

    :param search_folder: Directory to search within (recursive).
    :param file_name_filter: Pattern to match filenames (e.g., '*.txt').
    :return: Total size of matching files in MB (float, rounded to 2 decimals).
    """
    total_bytes = 0
    for root, dirs, files in os.walk(search_folder):
        for filename in files:
            if fnmatch.fnmatch(filename, file_name_filter):
                
                
                filepath = os.path.join(root, filename)
                try:
                    total_bytes += os.path.getsize(filepath)
                except OSError:
                    pass  # Skip unreadable files

    total_mb = total_bytes / (1024 * 1024)
    return round(total_mb, 2)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="wpeptxpdeyyctpxdbesqpvrvqvdtewry" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>sdwevvduwvtbtavdxefrxurfbxsaavac</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="fsxpvqpecxuutxauyvuqyescpptysaps" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>fucxrseapfpvtvqqytssursauqbcebdv</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="All files (MB)" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="sdwevvduwvtbtavdxefrxurfbxsaavac" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>rewbwvsxwsqytpsfxrapsrvxutxcrwsf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="String">*.bak</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>dvvxxxbxywbetyfvasbruquxswquqrut</ID>
        <DefaultValues>
            <DefaultValue Name="Script">import os
import fnmatch
import NemAll_Python_AllplanSettings as AllplanSettings

def function_to_execute(input):
    prj_path = AllplanSettings.AllplanPaths.GetCurPrjPath()
    return total_files_size_in_mb(prj_path, input)


def total_files_size_in_mb(search_folder, file_name_filter):
    """
    Calculates total size in MB of files matching file_name_filter in search_folder and subfolders.

    :param search_folder: Directory to search within (recursive).
    :param file_name_filter: Pattern to match filenames (e.g., '*.txt').
    :return: Total size of matching files in MB (float, rounded to 2 decimals).
    """
    total_bytes = 0
    for root, dirs, files in os.walk(search_folder):
        for filename in files:
            if fnmatch.fnmatch(filename, file_name_filter):
                
                
                filepath = os.path.join(root, filename)
                try:
                    total_bytes += os.path.getsize(filepath)
                except OSError:
                    pass  # Skip unreadable files

    total_mb = total_bytes / (1024 * 1024)
    return round(total_mb, 2)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="rewbwvsxwsqytpsfxrapsrvxutxcrwsf" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>xpbavtubewvqtaacauuqetvxbuqwrptb</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="dvvxxxbxywbetyfvasbruquxswquqrut" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>wrwpqruxtseqtqwyarcsyttsbpudtbfv</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="All backup files (MB)" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xpbavtubewvqtaacauuqetvxbuqwrptb" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>CheckboxInput</Name>
        <Enabled>True</Enabled>
        <ID>tstyxafbxqrqttbexxsqxqdsywfqubbp</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Delete all backup files" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>xxaeerevduwattqvyucqaprpfpapsddc</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="String">*.ndw.bak</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>perdtqwvruxvtvrxxcywfvvqwppufqqu</ID>
        <DefaultValues>
            <DefaultValue Name="Script">import os
import fnmatch
import NemAll_Python_AllplanSettings as AllplanSettings

def function_to_execute(input):
    prj_path = AllplanSettings.AllplanPaths.GetCurPrjPath()
    return total_files_size_in_mb(prj_path, input)


def total_files_size_in_mb(search_folder, file_name_filter):
    """
    Calculates total size in MB of files matching file_name_filter in search_folder and subfolders.

    :param search_folder: Directory to search within (recursive).
    :param file_name_filter: Pattern to match filenames (e.g., '*.txt').
    :return: Total size of matching files in MB (float, rounded to 2 decimals).
    """
    total_bytes = 0
    for root, dirs, files in os.walk(search_folder):
        for filename in files:
            if fnmatch.fnmatch(filename, file_name_filter):
                
                
                filepath = os.path.join(root, filename)
                try:
                    total_bytes += os.path.getsize(filepath)
                except OSError:
                    pass  # Skip unreadable files

    total_mb = total_bytes / (1024 * 1024)
    return round(total_mb, 2)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="xxaeerevduwattqvyucqaprpfpapsddc" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>tvdfdqyacqpbtyqebwxftesrypyfesar</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="perdtqwvruxvtvrxxcywfvvqwppufqqu" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>pervbxpsdtwvtfepxeerebpsqacqxwap</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="NDW backup files (MB)" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="tvdfdqyacqpbtyqebwxftesrypyfesar" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>CheckboxInput</Name>
        <Enabled>True</Enabled>
        <ID>xfbxrpubwttutpqtyvrasupuaxufdwva</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Delete NDW backup files" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>yypqrxsxquxutyxsavaxwfwwqpbvwuve</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xpbavtubewvqtaacauuqetvxbuqwrptb" Name="Output" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="tvdfdqyacqpbtyqebwxftesrypyfesar" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>ppvqdayatbextdutyexvspfwxvdxrppp</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="non-NDW backup files (MB)" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="yypqrxsxquxutyxsavaxwfwwqpbvwuve" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodeOutputTrueFalseSwitcher.pypsub</PyP>
        <Uuid>75392DFE-C50A-40AA-B149-696B4431DEC7</Uuid>
        <Name>OutputTrueFalseSwitcher</Name>
        <Enabled>True</Enabled>
        <ID>edxwpadsptattaecxweydtbyqapcwpyx</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="tstyxafbxqrqttbexxsqxqdsywfqubbp" Name="Checkbox" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="rewbwvsxwsqytpsfxrapsrvxutxcrwsf" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodeOutputTrueFalseSwitcher.pypsub</PyP>
        <Uuid>75392DFE-C50A-40AA-B149-696B4431DEC7</Uuid>
        <Name>OutputTrueFalseSwitcher</Name>
        <Enabled>True</Enabled>
        <ID>tvcsurtubexttqpyaparrtewxrvypquw</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="xfbxrpubwttutpqtyvrasupuaxufdwva" Name="Checkbox" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="xxaeerevduwattqvyucqaprpfpapsddc" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>scdxapqewswxttbabydtvvexvcrtwuqx</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="edxwpadsptattaecxweydtbyqapcwpyx" Name="TrueOutputObject" />
                <Link NodeId="tvcsurtubexttqpyaparrtewxrvypquw" Name="TrueOutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>wdcryfdtcqtxtxdabcberqdtbbqreusf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="String">*.ndw</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>vuadrdqbveqdtubwaubcsvwveftyqvxy</ID>
        <DefaultValues>
            <DefaultValue Name="Script">import os
import fnmatch
import NemAll_Python_AllplanSettings as AllplanSettings

def function_to_execute(input):
    prj_path = AllplanSettings.AllplanPaths.GetCurPrjPath()
    return total_files_size_in_mb(prj_path, input)


def total_files_size_in_mb(search_folder, file_name_filter):
    """
    Calculates total size in MB of files matching file_name_filter in search_folder and subfolders.

    :param search_folder: Directory to search within (recursive).
    :param file_name_filter: Pattern to match filenames (e.g., '*.txt').
    :return: Total size of matching files in MB (float, rounded to 2 decimals).
    """
    total_bytes = 0
    for root, dirs, files in os.walk(search_folder):
        for filename in files:
            if fnmatch.fnmatch(filename, file_name_filter):
                
                
                filepath = os.path.join(root, filename)
                try:
                    total_bytes += os.path.getsize(filepath)
                except OSError:
                    pass  # Skip unreadable files

    total_mb = total_bytes / (1024 * 1024)
    return round(total_mb, 2)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="wdcryfdtcqtxtxdabcberqdtbbqreusf" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>xbwtqfcuwbyxttdvyrxqqfawbrbxyxbr</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="vuadrdqbveqdtubwaubcsvwveftyqvxy" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>tvpftptrfywdtvwsbfapqccscadytpfv</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="All NDW files (MB)" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xbwtqfcuwbyxttdvyrxqqfawbrbxyxbr" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>ptwqyxdtyupdttsybvtfxpwyyxqxeafc</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="String">*.ndw</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>srbcwvsadveetwecxqwyrvbrfevydbvb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import os
import fnmatch
import NemAll_Python_AllplanSettings as AllplanSettings
import itertools

def function_to_execute(input):
    prj_path = AllplanSettings.AllplanPaths.GetCurPrjPath()
    return total_files_size_in_mb(prj_path, input)


def total_files_size_in_mb(search_folder, file_name_filter):
    """
    Calculates total size in MB of files matching file_name_filter in search_folder and subfolders.

    :param search_folder: Directory to search within (recursive).
    :param file_name_filter: Pattern to match filenames (e.g., '*.txt').
    :return: Total size of matching files in MB (float, rounded to 2 decimals).
    """
    total_files = 0
    file_sizes = {}
    for root, dirs, files in os.walk(search_folder):
        for filename in files:
            if fnmatch.fnmatch(filename, file_name_filter):
                total_files += 1
                
                
                filepath = os.path.join(root, filename)
                try:
                    file_size = os.path.getsize(filepath)
                    file_sizes[str(filename)] = file_size
                except OSError:
                    pass  # Skip unreadable files

    
    sorted_by_value_desc = dict(sorted(file_sizes.items(), key=lambda item: item[1], reverse=True))
    
    first_five_items = list(itertools.islice(sorted_by_value_desc.items(), 5))
    
    strings = []

    for key, value in first_five_items:
        file_size = round(value / 1024 / 1024, 3)
        string_line = f"{key}                    {file_size} MB"
        strings.append(string_line)
    
    return strings</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="ptwqyxdtyupdttsybvtfxpwyyxqxeafc" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListStringInput.pypsub</PyP>
        <Uuid>wxsuvssarfsqtcwsxxedqwuscwsxcqav</Uuid>
        <Name>ListStringInput</Name>
        <Enabled>True</Enabled>
        <ID>wquscvdsytdetypvywrvvppcptxduxaw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="ListLength">5</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Strings">
                <Link NodeId="srbcwvsadveetwecxqwyrvbrfevydbvb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>qvfxrttudtestqrrypxrfsqpdrwpvybw</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wquscvdsytdetypvywrvvppcptxduxaw" Name="Strings" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>qfybbbcxdqertbwvbpqyrexuuppdvpcr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="String">*.pdf</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>rbtuuaucvvdytxfaadbbdutdaxcfxqve</ID>
        <DefaultValues>
            <DefaultValue Name="Script">import os
import fnmatch
import NemAll_Python_AllplanSettings as AllplanSettings

def function_to_execute(input):
    prj_path = AllplanSettings.AllplanPaths.GetCurPrjPath()
    return total_files_size_in_mb(prj_path, input)


def total_files_size_in_mb(search_folder, file_name_filter):
    """
    Calculates total size in MB of files matching file_name_filter in search_folder and subfolders.

    :param search_folder: Directory to search within (recursive).
    :param file_name_filter: Pattern to match filenames (e.g., '*.txt').
    :return: Total size of matching files in MB (float, rounded to 2 decimals).
    """
    total_bytes = 0
    for root, dirs, files in os.walk(search_folder):
        for filename in files:
            if fnmatch.fnmatch(filename, file_name_filter):
                
                
                filepath = os.path.join(root, filename)
                try:
                    total_bytes += os.path.getsize(filepath)
                except OSError:
                    pass  # Skip unreadable files

    total_mb = total_bytes / (1024 * 1024)
    return round(total_mb, 2)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="qfybbbcxdqertbwvbpqyrexuuppdvpcr" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>xtufvaavveuetsepxufdvtvstuqstfpr</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="rbtuuaucvvdytxfaadbbdutdaxcfxqve" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>fscdaspqbwdvtpexyvpyxfcryqdpuwar</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="All PDF files (MB)" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xtufvaavveuetsepxufdvtvstuqstfpr" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListStringInput.pypsub</PyP>
        <Uuid>wxsuvssarfsqtcwsxxedqwuscwsxcqav</Uuid>
        <Name>ListStringInput</Name>
        <Enabled>True</Enabled>
        <ID>exfvyvatfqpqtscxypdaxwysrtyppqrq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Strings">[*.tif;*.bmp;*.jpg;*.png]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>wwfevaqyspqstxruydaqcewubdftpduw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import os
import fnmatch
import NemAll_Python_AllplanSettings as AllplanSettings

def function_to_execute(input):
    prj_path = AllplanSettings.AllplanPaths.GetCurPrjPath()
    return total_files_size_in_mb(prj_path, input)


def total_files_size_in_mb(search_folder, file_name_filters):
    """
    Calculates total size in MB of files matching file_name_filter in search_folder and subfolders.

    :param search_folder: Directory to search within (recursive).
    :param file_name_filter: Pattern to match filenames (e.g., '*.txt').
    :return: Total size of matching files in MB (float, rounded to 2 decimals).
    """
    total_bytes = 0
    for root, dirs, files in os.walk(search_folder):
        for filename in files:
            for file_name_filter in file_name_filters:
            
                if fnmatch.fnmatch(filename, file_name_filter):
                    
                    
                    filepath = os.path.join(root, filename)
                    try:
                        total_bytes += os.path.getsize(filepath)
                    except OSError:
                        pass  # Skip unreadable files

    total_mb = total_bytes / (1024 * 1024)
    return round(total_mb, 2)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="exfvyvatfqpqtscxypdaxwysrtyppqrq" Name="Strings" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>yedapqveaaxctwvsavpvwbeswaybprdy</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="wwfevaqyspqstxruydaqcewubdftpduw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>yqqcwyuuyduutvquyxqadxxduuyqarcd</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="All Image files (MB)" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="yedapqveaaxctwvsavpvwbeswaybprdy" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodePause.pypsub</PyP>
        <Uuid>7A721A7E-9DA5-451D-B180-98DA293A9006</Uuid>
        <Name>Pause</Name>
        <Enabled>True</Enabled>
        <ID>wuwpdtfqdwqqtaybxufufewwarsbpvxs</ID>
        <DefaultValues>
            <DefaultValue Name="Continue" Text="Delete selected backups" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="scdxapqewswxttbabydtvvexvcrtwuqx" Name="MergedList" />
                <Link NodeId="ppvqdayatbextdutyexvspfwxvdxrppp" Name="ValueInPalette" />
                <Link NodeId="tvpftptrfywdtvwsbfapqccscadytpfv" Name="ValueInPalette" />
                <Link NodeId="qvfxrttudtestqrrypxrfsqpdrwpvybw" Name="ValueInPalette" />
                <Link NodeId="fscdaspqbwdvtpexyvpyxfcryqdpuwar" Name="ValueInPalette" />
                <Link NodeId="yqqcwyuuyduutvquyxqadxxduuyqarcd" Name="ValueInPalette" />
                <Link NodeId="fucxrseapfpvtvqqytssursauqbcebdv" Name="ValueInPalette" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>ufvyrfarawurtytcycvdtxexccvvrefd</ID>
        <DefaultValues>
            <DefaultValue Name="Script">import os
import fnmatch
import NemAll_Python_AllplanSettings as AllplanSettings

def function_to_execute(input):
    prj_path = AllplanSettings.AllplanPaths.GetCurPrjPath()
    return total_files_size_in_mb(prj_path, input[0])


def total_files_size_in_mb(search_folder, file_name_filter):
    total_files = 0
    for root, dirs, files in os.walk(search_folder):
        for filename in files:
            if fnmatch.fnmatch(filename, file_name_filter):
                file_path = os.path.join(root, filename)
                try:
                    os.remove(file_path)
                    total_files += 1
                except OSError:
                    pass  # Skip unreadable files
    return total_files</DefaultValue>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="wuwpdtfqdwqqtaybxufufewwarsbpvxs" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodeRestartScript.pypsub</PyP>
        <Uuid>vctycsppvctxtwyuabxwufwvydqxytws</Uuid>
        <Name>RestartScript</Name>
        <Enabled>True</Enabled>
        <ID>qxxpsrpvbdbetxpabdyfevwspprdxvey</ID>
        <Constraints>
            <Constraint Name="NodeConnector">
                <Link NodeId="ufvyrfarawurtytcycvdtxexccvvrefd" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>
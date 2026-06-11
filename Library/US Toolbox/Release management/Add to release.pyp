<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="3" Text="Tab name">
            <Expander TextId="8" Text="Release selection">
                <Node ID="ewqdpfdeuueytudfxadsedsywspwruue" />
            </Expander>
            <Expander TextId="9" Text="Release properties">
                <Node ID="etrsprruaspqtbauabfstaetccptfyta" />
                <Node ID="axeftxxtsqestftyxvtpypftuqpprycp" />
                <Node ID="uarfeeyyeeyftfsebxvtwpdufpqpcrqx" />
            </Expander>
            <Expander TextId="10" Text="Confirm selection">
                <Node ID="bsbqsravqybetsecafraasaxfwwbwvvu" />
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
        <SubElements>Add to release csv.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>arxdtctvrwwatfpwyceexvrpqbudsctr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="String">ReleaseManagement.csv</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>dqedwpbcwvtstssexyryctxtybuyydyq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_AllplanSettings as AllplanSettings
def function_to_execute(file_name):
    return AllplanSettings.AllplanPaths.GetCurPrjPath() + file_name</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="arxdtctvrwwatfpwyceexvrpqbudsctr" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>rvdyxsxqyquftpdyayfxbfswbsyeevxu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="dqedwpbcwvtstssexyryctxtybuyydyq" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>byafetpscytwtutsaudptcppdfepdxsw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">from Utils.TabularDataUtil import read_csv
import csv

def function_to_execute(file_path):
    # table = read_csv(file_path)
    sep = ","
    # with open(file_path, "r") as file:
        # file.write("ID,Description,Status\n")
        
    with open(file_path, 'r') as csvfile:
    
        csvfile.readline()
        dialect = csv.Sniffer().sniff(csvfile.readline())
        csvfile.seek(0)
        reader   = list(csv.reader(csvfile, dialect))
        
    reader.pop(0)
    # reader = list(map(list, zip(*reader)))
    
    return reader</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="rvdyxsxqyquftpdyayfxbfswbsyeevxu" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>tdvpverwryywtdpwxdyfqvxacxdtxdpw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(lists):
    return lists[0]
                </DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="3">
                <Link NodeId="byafetpscytwtutsaudptcppdfepdxsw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>vpypfurbasxptwwbbqfqxucyyspbqwrr</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="tdvpverwryywtdpwxdyfqvxacxdtxdpw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\ComboBox\NodeStringComboBox.pypsub</PyP>
        <Uuid>00157391-e8a9-42d0-b0eb-7977b90ff4b4</Uuid>
        <Name>StringComboBox</Name>
        <Enabled>True</Enabled>
        <ID>ewqdpfdeuueytudfxadsedsywspwruue</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="Release ID">1111</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StringList">
                <Link NodeId="vpypfurbasxptwwbbqfqxucyyspbqwrr" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>uxebqtwuvferttrwxrwrxvyrdsbfqfst</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(lists):
    return lists[1]
                </DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="3">
                <Link NodeId="byafetpscytwtutsaudptcppdfepdxsw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>bvfuqqcxtbsatrpubrpaduuauwevaabc</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="uxebqtwuvferttrwxrwrxvyrdsbfqfst" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>ctfvyqecwbuvtqffarswpbtfqaqrdqfx</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Index">
                <Link NodeId="ewqdpfdeuueytudfxadsedsywspwruue" Name="SelectedIndex" />
            </Constraint>
            <Constraint Name="List">
                <Link NodeId="bvfuqqcxtbsatrpubrpaduuauwevaabc" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>teyfadytfftftepeysfffdvcvcbpppae</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="ctfvyqecwbuvtqffarswpbtfqaqrdqfx" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>etrsprruaspqtbauabfstaetccptfyta</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Release description" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="teyfadytfftftepeysfffdvcvcbpppae" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>aqruxaxqpvvctexqyvsbserdbbctwsep</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(lists):
    return lists[2]
                </DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="3">
                <Link NodeId="byafetpscytwtutsaudptcppdfepdxsw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>rrxqxyvqtcddtfdvbfvytpausabytqff</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="aqruxaxqpvvctexqyvsbserdbbctwsep" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>tpvyavqqtusutwcaxvdrqyfwcbxyxsvt</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Index">
                <Link NodeId="ewqdpfdeuueytudfxadsedsywspwruue" Name="SelectedIndex" />
            </Constraint>
            <Constraint Name="List">
                <Link NodeId="rrxqxyvqtcddtfdvbfvytpausabytqff" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>qqbwybtrvfxqtdbaawvpbaxssdfaspxp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="tpvyavqqtusutwcaxvdrqyfwcbxyxsvt" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>axeftxxtsqestftyxvtpypftuqpprycp</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Release status" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="qqbwybtrvfxqtdbaawvpbaxssdfaspxp" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>adbbcfbesuettyadyfseaebtbvryefwd</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(lists):
    return lists[3]
                </DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="3">
                <Link NodeId="byafetpscytwtutsaudptcppdfepdxsw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>vpaqxeecuvcstutcxefsfwvpetftdvcw</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="adbbcfbesuettyadyfseaebtbvryefwd" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>cpcvyxwfteuutrvuxfytxyurwcqrtqcv</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Index">
                <Link NodeId="ewqdpfdeuueytudfxadsedsywspwruue" Name="SelectedIndex" />
            </Constraint>
            <Constraint Name="List">
                <Link NodeId="vpaqxeecuvcstutcxefsfwvpetftdvcw" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>pbcbxfsrwrbytpvsydbrtwattedtdsxf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="cpcvyxwfteuutrvuxfytxyurwcqrtqcv" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>uarfeeyyeeyftfsebxvtwpdufpqpcrqx</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Bid item" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="pbcbxfsrwrbytpvsydbrtwattedtdsxf" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Selection\NodeSelectObjectsByAreaInput.pypsub</PyP>
        <Uuid>ddpvextxcuyptyvvxapaavcyrvtatdbu</Uuid>
        <Name>SelectObjectsByAreaInput</Name>
        <Enabled>True</Enabled>
        <ID>refdadfefbaatxvsbsqbeuqwvdttqewb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="DisplayText" Text="Select reinforcement" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodePause.pypsub</PyP>
        <Uuid>7A721A7E-9DA5-451D-B180-98DA293A9006</Uuid>
        <Name>Pause</Name>
        <Enabled>True</Enabled>
        <ID>bsbqsravqybetsecafraasaxfwwbwvvu</ID>
        <DefaultValues>
            <DefaultValue Name="Continue" Text="Apply" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="refdadfefbaatxvsbsqbeuqwvdttqewb" Name="SelectedObjects" />
                <Link NodeId="ewqdpfdeuueytudfxadsedsywspwruue" Name="String" />
                <Link NodeId="teyfadytfftftepeysfffdvcvcbpppae" Name="Output" />
                <Link NodeId="qqbwybtrvfxqtdbaawvpbaxssdfaspxp" Name="Output" />
                <Link NodeId="pbcbxfsrwrbytpvsydbrtwattedtdsxf" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>ywvuysywpdbuttdpyaysudduxaptfdtw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
import NemAll_Python_BaseElements as AllplanBaseElements

def function_to_execute(objects, id, description, status, bid_item):
    objects = objects if isinstance(objects, list) else [objects]
    BarReinforcement = AllplanElementAdapter.BaseElementAdapterList()
    for element in objects:
        parent = AllplanElementAdapter.BaseElementAdapterParentElementService.GetParentElement(element)
        while "null" not in str(parent):
            if str(parent) == "Place Bar Shape" or str(parent) == "Area reinforcement, multiple placements" or str(parent) == "Place in line":
            
                BarReinforcement.append(parent)
            parent = AllplanElementAdapter.BaseElementAdapterParentElementService.GetParentElement(parent)


    attr_list = []
    if id != "":
        attr_list.append((18115, id))
    if description != "":
        attr_list.append((18116, description))
    if status != "___":
        attr_list.append((18206, status))
    if bid_item != "___":
        attr_list.append((18117, bid_item))



    AllplanBaseElements.ElementsAttributeService.ChangeAttributes(attr_list, BarReinforcement)
    
    return 1</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="bsbqsravqybetsecafraasaxfwwbwvvu" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodeRestartScript.pypsub</PyP>
        <Uuid>vctycsppvctxtwyuabxwufwvydqxytws</Uuid>
        <Name>RestartScript</Name>
        <Enabled>True</Enabled>
        <ID>radabyuwcrbptueabdwaexbyswarawve</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="ResetToDefaultValues">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="NodeConnector">
                <Link NodeId="ywvuysywpdbuttdpyaysudduxaptfdtw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>
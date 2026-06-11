<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="1" Text="Tab name">
            <Expander TextId="6" Text="Release ID">
                <Node ID="frvvwxpybvxytxdwyyfayadpyyrrauca" />
                <Node ID="avprxrwceabetdraxcapxpyeattfewwe" />
            </Expander>
            <Expander TextId="7" Text="Release description">
                <Node ID="ytxtcuweybsrttybaadxccdpxqsveeud" />
                <Node ID="squwtcrxsrvctcxxafraveefstrexyvu" />
            </Expander>
            <Expander TextId="9" Text="Release status">
                <Node ID="bxbcwrdfeqxwtwfabutwccdbwedrrbvx" />
                <Node ID="yaeafucercqutcqrbvvrqpraqvwwwvre" />
            </Expander>
            <Expander TextId="35" Text="Bid item">
                <Node ID="rwbxsacsyusutefxbbprpfsqtsbetvfa" />
                <Node ID="scsprcppbqdutefaxucxyaqqufufsswy" />
            </Expander>
            <Expander TextId="15" Text="Apply changes">
                <Node ID="sdbfsaecedsptybwyucbyqwdbptaabya" />
                <Node ID="saydexcatcrttcccybtfbedteatfudpt" />
                <Node ID="aavqyuuvqaxxtwbrxsbbeytabfseyrrb" />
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
        <SubElements>Release manager csv.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>eprvcvesuxbdtyvfyadxqsabswtfwaxq</ID>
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
        <ID>uycsuwbqycfxtatbyabucvpccscyeswd</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_AllplanSettings as AllplanSettings
def function_to_execute(file_name):
    return AllplanSettings.AllplanPaths.GetCurPrjPath() + file_name</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="eprvcvesuxbdtyvfyadxqsabswtfwaxq" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>dbcppsrvcftctveybaxaestpebbwwxbv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="uycsuwbqycfxtatbyabucvpccscyeswd" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Selection\NodeSelectAllObjects.pypsub</PyP>
        <Uuid>ED145B90-469A-4E64-BCF5-479F5D130208</Uuid>
        <Name>SelectAllObjects</Name>
        <Enabled>True</Enabled>
        <ID>txfqqsvvxbtwttwyaeqqrfurebxeuerv</ID>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>aprxrawxevuytxxdayypcaabdbwpftrw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
import NemAll_Python_BaseElements as AllplanBaseElements
from Utils.TabularDataUtil import read_csv
import csv
import os.path

def function_to_execute(file_path, elements):
    if not os.path.exists(file_path):
        return file_path
    validElement = [AllplanElementAdapter.BarsLinearPlacement_TypeUUID,
                      AllplanElementAdapter.BarsCircularPlacement_TypeUUID,
                      AllplanElementAdapter.BarsLinearMultiPlacement_TypeUUID,
                      AllplanElementAdapter.BarsRotationalPlacement_TypeUUID,
                      AllplanElementAdapter.BarsRotationalSolidPlacement_TypeUUID,
                      AllplanElementAdapter.BarsSpiralPlacement_TypeUUID,
                      AllplanElementAdapter.BarsTangentionalPlacement_TypeUUID]

    listed_ids =[]
    for element in elements:
        if element == AllplanElementAdapter.BarsDefinition_TypeUUID:
            children = AllplanElementAdapter.BaseElementAdapterChildElementsService.GetChildModelElementsFromTree(element)
            for child in children:
                if child in validElement:
                    atts = dict(AllplanBaseElements.ElementsAttributeService.GetAttributes(child))
                    if 18115 in atts:                        
                        if atts[18206] == "Listed":
                            listed_ids.append(atts[18115])
                            
                     
    if len(listed_ids) == 0:
        return file_path
    
    with open(file_path, 'r') as csvfile:    
        csvfile.readline()
        dialect = csv.Sniffer().sniff(csvfile.readline())
        csvfile.seek(0)
        reader   = list(csv.reader(csvfile, dialect))
        
    ids = []
    descriptions = []
    statuses = []
    bid_items = []
    update_found = False
    for read in reader:
        ids.append(read[0])
        descriptions.append(read[1])
        if read[0] in listed_ids:
            if read[2] != "Listed":
                update_found = True
                statuses.append("Listed")
        else:
            statuses.append(read[2])
        bid_items.append(read[3])
    
    if not update_found:
        return file_path
        
    sep = ","
    file_name2 = file_path #+ "x"    
    
    with open(file_name2, "w") as file:        
        for id, description, status, bid_item in zip(ids, descriptions, statuses, bid_items):
            file.write(sep.join([id, description, status, bid_item]) + "\n")
    
    return file_path</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="dbcppsrvcftctveybaxaestpebbwwxbv" Name="Output" />
                <Link NodeId="txfqqsvvxbtwttwyaeqqrfurebxeuerv" Name="SelectedObjects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>adcwvasawqcwtaaxaeesxpxruweyqarr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">from Utils.TabularDataUtil import read_csv
import csv
import os.path

def function_to_execute(file_path):
    sep = ","
    #return [["balnk", "one", "Billed", "biditem1"]]
    if not os.path.exists(file_path):
        #return [["balnk", "one", "Billed"]]
        #return [["balnk", "one", "Billed"], ["balnk2", "two", "Detailed"]]
        return [[],[],[],[]]
        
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
                <Link NodeId="aprxrawxevuytxxdayypcaabdbwpftrw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>sxbdvevdradateacxsbvxtpbtdvabpps</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(lists):
    return lists[0]
                </DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="3">
                <Link NodeId="adcwvasawqcwtaaxaeesxpxruweyqarr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>btyrasvdwtdytqsfydtwestbaexvcvue</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="String"> + New release</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>ewcqucctbuudtctaapwbvxcqevsvybtq</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="sxbdvevdradateacxsbvxtpbtdvabpps" Name="Result" />
                <Link NodeId="btyrasvdwtdytqsfydtwestbaexvcvue" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\ComboBox\NodeStringComboBox.pypsub</PyP>
        <Uuid>00157391-e8a9-42d0-b0eb-7977b90ff4b4</Uuid>
        <Name>StringComboBox</Name>
        <Enabled>True</Enabled>
        <ID>frvvwxpybvxytxdwyyfayadpyyrrauca</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="Release ID" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="StringList">
                <Link NodeId="ewcqucctbuudtctaapwbvxcqevsvybtq" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>avprxrwceabetdraxcapxpyeattfewwe</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="New ID"></DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>abadxuspvrvttquyxebrtxwwwcrcbtvp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(lists):
    return lists[1]
                </DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="3">
                <Link NodeId="adcwvasawqcwtaaxaeesxpxruweyqarr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>uyaudsdtwqvuttdybxxqtfpydrtwqctr</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="abadxuspvrvttquyxebrtxwwwcrcbtvp" Name="Result" />
                <Link NodeId="btyrasvdwtdytqsfydtwestbaexvcvue" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>vyxvqsyautcqtffbatfvswbtddtesubt</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Index">
                <Link NodeId="frvvwxpybvxytxdwyyfayadpyyrrauca" Name="SelectedIndex" />
            </Constraint>
            <Constraint Name="List">
                <Link NodeId="uyaudsdtwqvuttdybxxqtfpydrtwqctr" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>xsptaacffbsdtybeyxcycexwuqcdvycf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="vyxvqsyautcqtffbatfvswbtddtesubt" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>ytxtcuweybsrttybaadxccdpxqsveeud</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Release description" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="xsptaacffbsdtybeyxcycexwuqcdvycf" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>squwtcrxsrvctcxxafraveefstrexyvu</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="New description"></DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>yvytdedqybbftpqcbycybvwstadutwur</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(lists):
    return lists[2]
                </DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="3">
                <Link NodeId="adcwvasawqcwtaaxaeesxpxruweyqarr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>xcvqrcxttcyctwvfbsytvqrcbeqxwqrp</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="yvytdedqybbftpqcbycybvwstadutwur" Name="Result" />
                <Link NodeId="btyrasvdwtdytqsfydtwestbaexvcvue" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>bwturvdastswtvrsxassbactbvyeupfv</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Index">
                <Link NodeId="frvvwxpybvxytxdwyyfayadpyyrrauca" Name="SelectedIndex" />
            </Constraint>
            <Constraint Name="List">
                <Link NodeId="xcvqrcxttcyctwvfbsytvqrcbeqxwqrp" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>yxqqssxequcvtcfqxqpervufxddbavtt</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="bwturvdastswtvrsxassbactbvyeupfv" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>bxbcwrdfeqxwtwfabutwccdbwedrrbvx</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Release status" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="yxqqssxequcvtcfqxqpervufxddbavtt" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListStringInput.pypsub</PyP>
        <Uuid>wxsuvssarfsqtcwsxxedqwuscwsxcqav</Uuid>
        <Name>ListStringInput</Name>
        <Enabled>True</Enabled>
        <ID>petdvepqcpxytvwfyuqecsdtcbubadpd</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="ListLength">8</DefaultValue>
            <DefaultValue Name="Strings">[Billed;Detailed;Fabricated;Listed;On Site;On Truck;Placed;____]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\ComboBox\NodeStringComboBox.pypsub</PyP>
        <Uuid>00157391-e8a9-42d0-b0eb-7977b90ff4b4</Uuid>
        <Name>StringComboBox</Name>
        <Enabled>True</Enabled>
        <ID>yaeafucercqutcqrbvvrqpraqvwwwvre</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="New status">____</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StringList">
                <Link NodeId="petdvepqcpxytvwfyuqecsdtcbubadpd" Name="Strings" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>wuxartessauxtuwcxacyaetfespeyfuq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(lists):
    return lists[3]
                </DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="3">
                <Link NodeId="adcwvasawqcwtaaxaeesxpxruweyqarr" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>pradvvvbeedptxecawvafbttudtfaeyp</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="wuxartessauxtuwcxacyaetfespeyfuq" Name="Result" />
                <Link NodeId="btyrasvdwtdytqsfydtwestbaexvcvue" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>acpcaasvptddtpeebrbyqebwtccrxqps</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Index">
                <Link NodeId="frvvwxpybvxytxdwyyfayadpyyrrauca" Name="SelectedIndex" />
            </Constraint>
            <Constraint Name="List">
                <Link NodeId="pradvvvbeedptxecawvafbttudtfaeyp" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>wvvfcdbetpydtfpxavutwqvetuvtdxvw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="acpcaasvptddtpeebrbyqebwtccrxqps" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>rwbxsacsyusutefxbbprpfsqtsbetvfa</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Bid item" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wvvfcdbetpydtfpxavutwqvetuvtdxvw" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>pcqtqfetcvedtraeaqrpupvvdseaaeqa</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="String">BiditemManagement.csv</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>cdbtcsparxautecbascuqesrqdexefau</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_AllplanSettings as AllplanSettings
def function_to_execute(file_name):
    return AllplanSettings.AllplanPaths.GetCurPrjPath() + file_name</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="pcqtqfetcvedtraeaqrpupvvdseaaeqa" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>bxccwewyeuyetqyxaxtfxcxafavdvbwq</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="cdbtcsparxautecbascuqesrqdexefau" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>ypsrvcdwxtfatbrsyydedctsfxquvvva</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import os.path

def function_to_execute(file_path):

    if not os.path.exists(file_path):
        return ["Bid items"]

    with open(file_path, 'r') as file:
        lines = [line.rstrip() for line in file]
        
    return lines</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="bxccwewyeuyetqyxaxtfxcxafavdvbwq" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListPopFront.pypsub</PyP>
        <Uuid>919f89c5-e560-48f4-8925-d2f8c78fb3e4</Uuid>
        <Name>ListPopFront</Name>
        <Enabled>True</Enabled>
        <ID>rcxwvwewbxqytqepxyaqdttdbuxatcet</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="ypsrvcdwxtfatbrsyydedctsfxquvvva" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>defpcxqbququtccybsesvxsruqeedpaf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="String">____</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListMerge.pypsub</PyP>
        <Uuid>qcdtwxpfrdvbtqdyxbwfqufpyeuyeaeb</Uuid>
        <Name>ListMerge</Name>
        <Enabled>True</Enabled>
        <ID>aewtexxdtdxwtuatbqtvwbewwbcxxuqs</ID>
        <Constraints>
            <Constraint Name="ListsToMerge">
                <Link NodeId="rcxwvwewbxqytqepxyaqdttdbuxatcet" Name="PopList" />
                <Link NodeId="defpcxqbququtccybsesvxsruqeedpaf" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\ComboBox\NodeStringComboBox.pypsub</PyP>
        <Uuid>00157391-e8a9-42d0-b0eb-7977b90ff4b4</Uuid>
        <Name>StringComboBox</Name>
        <Enabled>True</Enabled>
        <ID>scsprcppbqdutefaxucxyaqqufufsswy</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="New bid item">____</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StringList">
                <Link NodeId="aewtexxdtdxwtuatbqtvwbewwbcxxuqs" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>CheckboxInput</Name>
        <Enabled>True</Enabled>
        <ID>sdbfsaecedsptybwyucbyqwdbptaabya</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Delete" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>CheckboxInput</Name>
        <Enabled>True</Enabled>
        <ID>saydexcatcrttcccybtfbedteatfudpt</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Confirm delete" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListLength.pypsub</PyP>
        <Uuid>syadurdfbtxrtvtbyfctqesvcsxfbawx</Uuid>
        <Name>ListLength</Name>
        <Enabled>True</Enabled>
        <ID>vuuxbrauurdatxxwxsdpbcputecewccu</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="sxbdvevdradateacxsbvxtpbtdvabpps" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>barstxytscpetxycxfccwcfyxseywqxx</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vuuxbrauurdatxxwxsdpbcputecewccu" Name="Length" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="sxbdvevdradateacxsbvxtpbtdvabpps" Name="Result" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="ewcqucctbuudtctaapwbvxcqevsvybtq" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\LogicalOperators\NodeOperatorAnd.pypsub</PyP>
        <Uuid>180CDB6E-43AD-4924-8F58-903721C4FB6D</Uuid>
        <Name>OperatorAnd</Name>
        <Enabled>True</Enabled>
        <ID>fupvwqspxusdtadcaqqxdwxyeeeewvxb</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="sdbfsaecedsptybwyucbyqwdbptaabya" Name="Checkbox" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="saydexcatcrttcccybtfbedteatfudpt" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>fuaxpwrbccbttdxubvrfprcwwpswvqyy</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(input, index, items, delete):
    items = items if type(items) is list else [items]
    if delete:
        items.pop(index)
    elif not (input == "" or input == "____"):
        if index &gt;= len(items):
            items.append(input)
        else:
            items[index] = input
    return items</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="avprxrwceabetdraxcapxpyeattfewwe" Name="String" />
                <Link NodeId="frvvwxpybvxytxdwyyfayadpyyrrauca" Name="SelectedIndex" />
                <Link NodeId="barstxytscpetxycxfccwcfyxseywqxx" Name="OutputObject" />
                <Link NodeId="fupvwqspxusdtadcaqqxdwxyeeeewvxb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>sbppebctbqqwtxbraftsvvqxtabcfdup</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vuuxbrauurdatxxwxsdpbcputecewccu" Name="Length" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="abadxuspvrvttquyxebrtxwwwcrcbtvp" Name="Result" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="uyaudsdtwqvuttdybxxqtfpydrtwqctr" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>tufsepqaeaectqqvyvayxfdddxbuqwcv</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Script">
                <Link NodeId="fuaxpwrbccbttdxubvrfprcwwpswvqyy" Name="Script" />
            </Constraint>
            <Constraint Name="Parameter">
                <Link NodeId="squwtcrxsrvctcxxafraveefstrexyvu" Name="String" />
                <Link NodeId="frvvwxpybvxytxdwyyfayadpyyrrauca" Name="SelectedIndex" />
                <Link NodeId="sbppebctbqqwtxbraftsvvqxtabcfdup" Name="OutputObject" />
                <Link NodeId="fupvwqspxusdtadcaqqxdwxyeeeewvxb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>ttxqfeyyxrsvtxdfbwfeqxvxpybxdcrt</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vuuxbrauurdatxxwxsdpbcputecewccu" Name="Length" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="yvytdedqybbftpqcbycybvwstadutwur" Name="Result" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="xcvqrcxttcyctwvfbsytvqrcbeqxwqrp" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>qasxvxuxvdbttdxqbwrxspcfracbepwt</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Script">
                <Link NodeId="tufsepqaeaectqqvyvayxfdddxbuqwcv" Name="Script" />
            </Constraint>
            <Constraint Name="Parameter">
                <Link NodeId="yaeafucercqutcqrbvvrqpraqvwwwvre" Name="String" />
                <Link NodeId="frvvwxpybvxytxdwyyfayadpyyrrauca" Name="SelectedIndex" />
                <Link NodeId="ttxqfeyyxrsvtxdfbwfeqxvxpybxdcrt" Name="OutputObject" />
                <Link NodeId="fupvwqspxusdtadcaqqxdwxyeeeewvxb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>sdpftudeeppwtawuarprdbrfavusaytf</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vuuxbrauurdatxxwxsdpbcputecewccu" Name="Length" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="wuxartessauxtuwcxacyaetfespeyfuq" Name="Result" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="pradvvvbeedptxecawvafbttudtfaeyp" Name="MergedList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>adwcsdydedfctewybycavvccdwbqqatc</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Script">
                <Link NodeId="tufsepqaeaectqqvyvayxfdddxbuqwcv" Name="Script" />
            </Constraint>
            <Constraint Name="Parameter">
                <Link NodeId="scsprcppbqdutefaxucxyaqqufufsswy" Name="String" />
                <Link NodeId="frvvwxpybvxytxdwyyfayadpyyrrauca" Name="SelectedIndex" />
                <Link NodeId="sdpftudeeppwtawuarprdbrfavusaytf" Name="OutputObject" />
                <Link NodeId="fupvwqspxusdtadcaqqxdwxyeeeewvxb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodePause.pypsub</PyP>
        <Uuid>7A721A7E-9DA5-451D-B180-98DA293A9006</Uuid>
        <Name>Pause</Name>
        <Enabled>True</Enabled>
        <ID>aavqyuuvqaxxtwbrxsbbeytabfseyrrb</ID>
        <DefaultValues>
            <DefaultValue Name="Continue" Text="Apply changes" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="dbcppsrvcftctveybaxaestpebbwwxbv" Name="Output" />
                <Link NodeId="fuaxpwrbccbttdxubvrfprcwwpswvqyy" Name="Result" />
                <Link NodeId="tufsepqaeaectqqvyvayxfdddxbuqwcv" Name="Result" />
                <Link NodeId="qasxvxuxvdbttdxqbwrxspcfracbepwt" Name="Result" />
                <Link NodeId="adwcsdydedfctewybycavvccdwbqqatc" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Selection\NodeSelectAllObjects.pypsub</PyP>
        <Uuid>ED145B90-469A-4E64-BCF5-479F5D130208</Uuid>
        <Name>SelectAllObjects</Name>
        <Enabled>True</Enabled>
        <ID>sfsuxxddtbrrtaxrabbycdyqefutpaas</ID>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>twuattyufqpftfvbarbbyaqyapeyqexu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
import NemAll_Python_BaseElements as AllplanBaseElements

def function_to_execute(file_name, ids, descriptions, statuses, bid_items):    # add the parameter here
    sep = ","
    file_name2 = file_name #+ "x"
    ids = ids if type(ids) is list else [ids]
    descriptions = descriptions if type(descriptions) is list else [descriptions]
    statuses = statuses if type(statuses) is list else [statuses]
    bid_items = bid_items if type(bid_items) is list else [bid_items]
    
    with open(file_name2, "w") as file:
        file.write("ID,Description,Status,BidItems\n")
        
        for id, description, status, bid_item in zip(ids, descriptions, statuses, bid_items):
            file.write(sep.join([id, description, status, bid_item]) + "\n")
        
    return ids, descriptions, statuses, bid_items</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="aavqyuuvqaxxtwbrxsbbeytabfseyrrb" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>pypttpxpyavutcpcxfyaerawtcufctpb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter
import NemAll_Python_BaseElements as AllplanBaseElements

def function_to_execute(elements, data):
    ids = data[0]
    descriptions = data[1]
    statuses = data[2]
    bid_items = data[3]
    ids = ids if type(ids) is list else [ids]
    descriptions = descriptions if type(descriptions) is list else [descriptions]
    statuses = statuses if type(statuses) is list else [statuses]
    bid_items = bid_items if type(bid_items) is list else [bid_items]
    
        
        
    validElement = [AllplanElementAdapter.BarsLinearPlacement_TypeUUID,
                      AllplanElementAdapter.BarsCircularPlacement_TypeUUID,
                      AllplanElementAdapter.BarsLinearMultiPlacement_TypeUUID,
                      AllplanElementAdapter.BarsRotationalPlacement_TypeUUID,
                      AllplanElementAdapter.BarsRotationalSolidPlacement_TypeUUID,
                      AllplanElementAdapter.BarsSpiralPlacement_TypeUUID,
                      AllplanElementAdapter.BarsTangentionalPlacement_TypeUUID]

    ids_found = []
    for element in elements:
        if element == AllplanElementAdapter.BarsDefinition_TypeUUID:
            children = AllplanElementAdapter.BaseElementAdapterChildElementsService.GetChildModelElementsFromTree(element)
            for child in children:
                if child in validElement:
                    atts = dict(AllplanBaseElements.ElementsAttributeService.GetAttributes(child))
                    if 18115 in atts:
                        ids_found.append(atts[18115])
                        found = False
                        for id, description, status, bid_item in zip(ids, descriptions, statuses, bid_items):
                            if str(atts[18115]) == id:
                                found = True
                                attribute_list = []
                                attribute_list.append((18116, description))
                                attribute_list.append((18206, status))
                                attribute_list.append((18117, bid_item))
                                
                                BarReinforcement = AllplanElementAdapter.BaseElementAdapterList()
                                BarReinforcement.append(child)
                                AllplanBaseElements.ElementsAttributeService.ChangeAttributes(attribute_list, BarReinforcement)  
                        
                        if not found:
                            attribute_list = []
                            attribute_list.append((18115, ""))
                            attribute_list.append((18116, ""))
                            attribute_list.append((18206, ""))
                            attribute_list.append((18117, ""))
                            
                            BarReinforcement = AllplanElementAdapter.BaseElementAdapterList()
                            BarReinforcement.append(child)
                            AllplanBaseElements.ElementsAttributeService.ChangeAttributes(attribute_list, BarReinforcement)  
        
        
    return ids
</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="sfsuxxddtbrrtaxrabbycdyqefutpaas" Name="SelectedObjects" />
                <Link NodeId="twuattyufqpftfvbarbbyaqyapeyqexu" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodeRestartScript.pypsub</PyP>
        <Uuid>vctycsppvctxtwyuabxwufwvydqxytws</Uuid>
        <Name>RestartScript</Name>
        <Enabled>True</Enabled>
        <ID>yxfyucvaxwrttuydavafcdeebaswuabf</ID>
        <DefaultValues>
            <DefaultValue Name="ResetToDefaultValues">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="NodeConnector">
                <Link NodeId="pypttpxpyavutcpcxfyaerawtcufctpb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>
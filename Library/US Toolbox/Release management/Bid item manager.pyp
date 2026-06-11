<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="1" Text="Tab name">
            <Expander TextId="6" Text="Release ID">
                <Node ID="frvvwxpybvxytxdwyyfayadpyyrrauca" />
                <Node ID="avprxrwceabetdraxcapxpyeattfewwe" />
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
        <SubElements>Bid item manager.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>eprvcvesuxbdtyvfyadxqsabswtfwaxq</ID>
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
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>adcwvasawqcwtaaxaeesxpxruweyqarr</ID>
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
                <Link NodeId="dbcppsrvcftctveybaxaestpebbwwxbv" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Modify\NodeListPopFront.pypsub</PyP>
        <Uuid>919f89c5-e560-48f4-8925-d2f8c78fb3e4</Uuid>
        <Name>ListPopFront</Name>
        <Enabled>True</Enabled>
        <ID>yxwvrswyvwcqtuywxbtdbytrstdtddyd</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="List">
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
            <DefaultValue Name="String"> + New bid item</DefaultValue>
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
                <Link NodeId="yxwvrswyvwcqtuywxbtdbytrstdtddyd" Name="PopList" />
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
            <DefaultValue Name="String" Text="Bid item"> + New bid item</DefaultValue>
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
            <DefaultValue Name="String" Text="New name"></DefaultValue>
        </DefaultValues>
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
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorIncrement.pypsub</PyP>
        <Uuid>ybeprerescyvtaeuxscqyybqvsyvusbv</Uuid>
        <Name>OperatorIncrement</Name>
        <Enabled>True</Enabled>
        <ID>csdqxavdafeutvayaqqppbvfxaafqtby</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="frvvwxpybvxytxdwyyfayadpyyrrauca" Name="SelectedIndex" />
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
        if index &lt; len(items):
            items.pop(index)
    elif input != "" and input not in items:
        if index &gt;= len(items):
            items.append(input)
        else:
            items[index] = input
    return items</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="avprxrwceabetdraxcapxpyeattfewwe" Name="String" />
                <Link NodeId="csdqxavdafeutvayaqqppbvfxaafqtby" Name="Result" />
                <Link NodeId="adcwvasawqcwtaaxaeesxpxruweyqarr" Name="Result" />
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
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>twuattyufqpftfvbarbbyaqyapeyqexu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(file_name, items):    # add the parameter here
    sep = ","
    file_name2 = file_name #+ "x"
    items = items if type(items) is list else [items]
    
    with open(file_name2, "w") as file:
        for item in items:
            file.write(item + "\n")
        
    return file_name2
</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="aavqyuuvqaxxtwbrxsbbeytabfseyrrb" Name="Objects" />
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
                <Link NodeId="twuattyufqpftfvbarbbyaqyapeyqexu" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>
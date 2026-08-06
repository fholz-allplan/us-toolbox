<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="2" Text="Tab name">
            <Expander TextId="12" Text="This tool exports an .xml file for Alllpan bar mark colors">
                <Node ID="xysqtfrdvqvwtcbsxywpbwprcdvyyapp" />
            </Expander>
            <Expander TextId="8" Text="Settings">
                <Node ID="xfvptrweqqryterbxceyxfaeuupefquf" />
                <Node ID="dpfyqvpvpbvttqwsbycbdpytvctbcvub" />
                <Node ID="eycuvwsxcfqdtauxaqqttadqqdbbdvfw" />
            </Expander>
            <Expander TextId="9" Text="Colors to be skipped">
                <Node ID="bpcfbuacqqtrtuptactpauwudpvyvqqw" />
            </Expander>
            <Expander TextId="10" Text="Confirm settings before saving file">
                <Node ID="eqwuaervsuertctuapvffsrddyfdxuxe" />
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
        <SubElements>Bar mark colors.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>xysqtfrdvqvwtcbsxywpbwprcdvyyapp</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="Import resulting file">in Options &gt; Animation</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>&gt;no of marks</Name>
        <Enabled>True</Enabled>
        <ID>xfvptrweqqryterbxceyxfaeuupefquf</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="Number of marks">100</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeIntegerInput.pypsub</PyP>
        <Uuid>f0c44120-9991-4455-8159-81a856296956</Uuid>
        <Name>&gt;max color</Name>
        <Enabled>True</Enabled>
        <ID>dpfyqvpvpbvttqwsbycbdpytvctbcvub</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="Max color">16</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;linearize</Name>
        <Enabled>True</Enabled>
        <ID>eycuvwsxcfqdtauxaqqttadqqdbbdvfw</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Linearize">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListIntegerInput.pypsub</PyP>
        <Uuid>dxytycqtdddwtwepyyfxybecbawtruyd</Uuid>
        <Name>&gt;colors to be skipped</Name>
        <Enabled>True</Enabled>
        <ID>bpcfbuacqqtrtuptactpauwudpvyvqqw</ID>
        <DefaultValues>
            <DefaultValue Name="ListLength">2</DefaultValue>
            <DefaultValue Name="Number" Text="_">Color number</DefaultValue>
            <DefaultValue Name="Numbers" Text="Color number">[2;9]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Dialogs\NodeSaveFileDialog.pypsub</PyP>
        <Uuid>A5F86B49-FA66-4D73-88D7-DD54BBAFAC23</Uuid>
        <Name>SaveFileDialog</Name>
        <Enabled>True</Enabled>
        <ID>eqwuaervsuertctuapvffsrddyfdxuxe</ID>
        <DefaultValues>
            <DefaultValue Name="FileNameExtension" Visible="false">.xml</DefaultValue>
            <DefaultValue Name="FilePath" Visible="false">C:\Users\Frank\Desktop\colors9.xml</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>vrqvyqxbqetdtwqsayebtuqvcpdasasb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_AllplanSettings as AllplanSettings

def function_to_execute(number_of_marks, colors_skipped, highest_color, linearize, file_path, text):
    colors_skipped = colors_skipped if isinstance(colors_skipped, list) else [colors_skipped]

    if linearize:
        end_string = ""
        one_tab = ""
        two_tab = ""
    else:
        end_string = "\n"
        one_tab = "	"
        two_tab = "		"
        
    # usr_path = AllplanSettings.AllplanPaths.GetUsrPath()
    # file_path = usr_path + "barPosNrColor.xml"
    f = open(file_path, "w", encoding="utf-8-sig")
    # f = open(r"C:\Users\Frank\Desktop\colors.xml", "w")
    f.write("&lt;?xml version=\"1.0\" encoding=\"utf-8\"?&gt;" + end_string + "&lt;definitions&gt;" + end_string)    
        
    marks = []
    colors = []
    
    color = 1
    mark = 0
    while mark &lt; number_of_marks:    
        mark += 1
        color += 1
        
        while color in colors_skipped:
            color += 1        
            
        if color &gt; highest_color:
            color = 3
        
        marks.append(mark)
        colors.append(colors)
        
        f.write(one_tab + "&lt;definition&gt;" + end_string)
        f.write(two_tab + "&lt;posnr&gt;" + str(mark) + "&lt;/posnr&gt;" + end_string)
        f.write(two_tab + "&lt;color&gt;" + str(color) + "&lt;/color&gt;" + end_string)
        f.write(one_tab + "&lt;/definition&gt;" + end_string)

    f.write("&lt;/definitions&gt;")
    f.close() 
   
   
    return [marks, colors]</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="xfvptrweqqryterbxceyxfaeuupefquf" Name="Value" />
                <Link NodeId="bpcfbuacqqtrtuptactpauwudpvyvqqw" Name="Numbers" />
                <Link NodeId="dpfyqvpvpbvttqwsbycbdpytvctbcvub" Name="Value" />
                <Link NodeId="eycuvwsxcfqdtauxaqqttadqqdbbdvfw" Name="Checkbox" />
                <Link NodeId="eqwuaervsuertctuapvffsrddyfdxuxe" Name="FilePath" />
                <Link NodeId="xysqtfrdvqvwtcbsxywpbwprcdvyyapp" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>
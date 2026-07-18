<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="1" Text="Main page">
            <Expander TextId="19" Text="Page properties">
                <Node ID="pqqeraruvucdtqsbadrpvdysspqtqexc" />
                <Node ID="uvtfsbuvusuctuudyrdceqqtyuqyeyvu" />
                <Node ID="vasybpqxstattpbtasdxxpwqcyfcrbfa" />
                <Node ID="xvudqesbsxfwtecvbvcsspuxqsuvwuub" />
                <Node ID="uytcbptdctpatwceavarrqyfdeaauyst" />
            </Expander>
            <Expander TextId="25" Text="Format">
                <Node ID="saefbwbwdfauteavyxvvsfyqesuveudd" />
            </Expander>
        </Tab>
        <Tab TextId="22" Text="Settings">
            <Expander TextId="20" Text="Page sizes">
                <Node ID="qadstcrrvdvatvstxrsssccrdbrvpxsq" />
            </Expander>
            <Expander TextId="21" Text="Scales">
                <Node ID="wateferucubatdrcypvexrsbfccftsed" />
            </Expander>
        </Tab>
    </PropertyPalette>
    <Script>
        <Name>NodeScript.py</Name>
        <Title>NodeScript</Title>
        <Version>2.0.0</Version>
        <VSPlacementPointInput>True</VSPlacementPointInput>
        <VSMultiPlacement>True</VSMultiPlacement>
        <Interactor>True</Interactor>
        <ReadLastInput>True</ReadLastInput>
        <SubElements>Layout frame.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\TupleControls\NodeTupleListInput.pypsub</PyP>
        <Uuid>c3c55213-e94e-4678-80f6-f7188d3084cf</Uuid>
        <Name>&gt;page sizes</Name>
        <Enabled>True</Enabled>
        <ID>qadstcrrvdvatvstxrsssccrdbrvpxsq</ID>
        <DefaultValues>
            <DefaultValue Name="RowCount" Text="Page sizes in list">4</DefaultValue>
            <DefaultValue Name="ValueType1">1015</DefaultValue>
            <DefaultValue Name="ValueType2">1015</DefaultValue>
            <DefaultValue Name="ValueType3">1011</DefaultValue>
            <DefaultValue Name="ValueListAsString">[(RowText=1|Value1=215.89999999999998|Value2=279.4);(RowText=2|Value1=279.4|Value2=431.79999999999995);(RowText=3|Value1=609.5999999999999|Value2=914.4);(RowText=4|Value1=914.4|Value2=1219.1999999999998)]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>yvudqxvaqesctfyxyubycapepqyparqs</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(tuple_list):
    
    return tuple_list[1]
    

    return 1</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="qadstcrrvdvatvstxrsssccrdbrvpxsq" Name="ValueList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>cbpsrerdtbtetrvpawesxwtsvqvctqpe</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">from math import floor
from fractions import Fraction

def function_to_execute(value):
    
    if not value:
        return "0" + chr(39)

    value /= 25.4
    
    denominator = 16
    
    inches  = int(floor(value))
    numer   = int(round(denominator * (value - inches)))    
    
    if numer == denominator:
        inches += 1
        numer = 0
    
    fractions = Fraction(numer, denominator)

    show = str(inches)
    
    if fractions: 
        show += ' ' + str(fractions)
        
    show += chr(34)
    
    return show

</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="yvudqxvaqesctfyxyubycapepqyparqs" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>wtrbpwqeyftctrruxdppepxwrxdcvuyw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(tuple_list):
    
    return tuple_list[2]
    

    return 1</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="qadstcrrvdvatvstxrsssccrdbrvpxsq" Name="ValueList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>ruvdxaeexvustxstawppedrdfreqyxea</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Script">
                <Link NodeId="cbpsrerdtbtetrvpawesxwtsvqvctqpe" Name="Script" />
            </Constraint>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="wtrbpwqeyftctrruxdppepxwrxdcvuyw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>wwcxufauystttxfuxupqdwutyvdbccaw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(first, second): 
    return first + " x " + second
                </DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="cbpsrerdtbtetrvpawesxwtsvqvctqpe" Name="Result" />
                <Link NodeId="ruvdxaeexvustxstawppedrdfreqyxea" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\ComboBox\NodeStringComboBox.pypsub</PyP>
        <Uuid>00157391-e8a9-42d0-b0eb-7977b90ff4b4</Uuid>
        <Name>&gt;page size</Name>
        <Enabled>True</Enabled>
        <ID>pqqeraruvucdtqsbadrpvdysspqtqexc</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="Page size">11" x 17"</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StringList">
                <Link NodeId="wwcxufauystttxfuxupqdwutyvdbccaw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListStringInput.pypsub</PyP>
        <Uuid>wxsuvssarfsqtcwsxxedqwuscwsxcqav</Uuid>
        <Name>&gt;scales</Name>
        <Enabled>True</Enabled>
        <ID>wateferucubatdrcypvexrsbfccftsed</ID>
        <DefaultValues>
            <DefaultValue Name="ListLength" Text="Scales in list">16</DefaultValue>
            <DefaultValue Name="String" Text="Item number" />
            <DefaultValue Name="Strings" Text="Scale">[1:1     12" = 1';1:2     6" = 1';1:4     3" = 1';1:8     1-1/2" = 1';1:12     1" = 1';1:16     3/4" = 1';1:24     1/2" = 1';1:32     3/8" = 1';1:48     1/4" = 1';1:64     3/16" = 1';1:96     1/8" = 1';1:120     1" = 10';1:128     3/32" = 1';1:192     1/16" = 1';1:240     1" = 20';1:360     1" = 30']</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\ComboBox\NodeStringComboBox.pypsub</PyP>
        <Uuid>00157391-e8a9-42d0-b0eb-7977b90ff4b4</Uuid>
        <Name>&gt;scale</Name>
        <Enabled>True</Enabled>
        <ID>uvtfsbuvusuctuudyrdceqqtyuqyeyvu</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="Scale">1:16     3/4" = 1'</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StringList">
                <Link NodeId="wateferucubatdrcypvexrsbfccftsed" Name="Strings" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeRadioButtonGroup.pypsub</PyP>
        <Uuid>8DBFE38F-EFD8-48C4-9510-F5EC76E0F345</Uuid>
        <Name>&gt;orientation</Name>
        <Enabled>True</Enabled>
        <ID>vasybpqxstattpbtasdxxpwqcyfcrbfa</ID>
        <DefaultValues>
            <DefaultValue Name="RadioButtonGroup" Text="Orientation">1</DefaultValue>
            <DefaultValue Name="Value0" Text="Portrait" />
            <DefaultValue Name="Value1" Text="Landscape" />
            <DefaultValue Name="Value2" Text="_" />
            <DefaultValue Name="Value3" Text="_" />
            <DefaultValue Name="Value4" Text="_" />
            <DefaultValue Name="Value5" Text="_" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>#border</Name>
        <Enabled>True</Enabled>
        <ID>xvudqesbsxfwtecvbvcsspuxqsuvwuub</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Include border">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>#border width</Name>
        <Enabled>True</Enabled>
        <ID>uytcbptdctpatwceavarrqyfdeaauyst</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Border width">6.35</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="xvudqesbsxfwtecvbvcsspuxqsuvwuub" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListItem.pypsub</PyP>
        <Uuid>qrrxaafrcpveteaaaapdpwsrdbpafpwr</Uuid>
        <Name>ListItem</Name>
        <Enabled>True</Enabled>
        <ID>bdcpbptvqbwxtdbtyrrvttqtrutcdquq</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Index">
                <Link NodeId="pqqeraruvucdtqsbadrpvdysspqtqexc" Name="SelectedIndex" />
            </Constraint>
            <Constraint Name="List">
                <Link NodeId="qadstcrrvdvatvstxrsssccrdbrvpxsq" Name="ValueList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeGetNamedTupleField.pypsub</PyP>
        <Uuid>73c13211-b179-4c44-b5cb-45619c8c2028</Uuid>
        <Name>GetNamedTupleField</Name>
        <Enabled>True</Enabled>
        <ID>bdaaavfcwsydtbfvywrtbatsquabuwps</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="FieldName">Value2</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="NamedTuple">
                <Link NodeId="bdcpbptvqbwxtdbtyrrvttqtrutcdquq" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeGetNamedTupleField.pypsub</PyP>
        <Uuid>73c13211-b179-4c44-b5cb-45619c8c2028</Uuid>
        <Name>GetNamedTupleField</Name>
        <Enabled>True</Enabled>
        <ID>wqdyacxbpepxtwqsbpbpwattvcvetptf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="FieldName">Value1</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="NamedTuple">
                <Link NodeId="bdcpbptvqbwxtdbtyrrvttqtrutcdquq" Name="Element" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>yfpaxdufbeeptyccafytavssbffpqwuv</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vasybpqxstattpbtasdxxpwqcyfcrbfa" Name="Value" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="bdaaavfcwsydtbfvywrtbatsquabuwps" Name="Value" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="wqdyacxbpepxtwqsbpbpwattvcvetptf" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>vpeuuxpqsyywtvddaebqqpapdpduvfsu</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vasybpqxstattpbtasdxxpwqcyfcrbfa" Name="Value" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="wqdyacxbpepxtwqsbpbpwattvcvetptf" Name="Value" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="bdaaavfcwsydtbfvywrtbatsquabuwps" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>wyucrexvddaytyxxxqbevuydcqssvfvv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(value):    # add the parameter here
    """ implement the script code here """

    return value.split()[0].split(":")[1]

                </DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="uvtfsbuvusuctuudyrdceqqtyuqyeyvu" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>qdypxevxyqcetruuxqdrbbxuvwwswvvy</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="wyucrexvddaytyxxxqbevuydcqssvfvv" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorMultiplication.pypsub</PyP>
        <Uuid>fbcuxevdqxqetvsbbscpfpsssvbeywqe</Uuid>
        <Name>OperatorMultiplication</Name>
        <Enabled>True</Enabled>
        <ID>ccuuwvfyccbytdeuytevafeppqsdcdxy</ID>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="yfpaxdufbeeptyccafytavssbffpqwuv" Name="OutputObject" />
                <Link NodeId="vpeuuxpqsyywtvddaebqqpapdpduvfsu" Name="OutputObject" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="qdypxevxyqcetruuxqdrbbxuvwwswvvy" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>#page rectangle</Name>
        <Enabled>True</Enabled>
        <ID>tvpxeyueasyptruryddftxupvfccdyea</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo

def function_to_execute(length, width):    # add the parameter here
    """ implement the script code here """

    return AllplanGeo.Polygon2D.CreateRectangle(AllplanGeo.Point2D(0.0, 0.0), AllplanGeo.Point2D(length, width))</DefaultValue>
            <DefaultValue Name="CreateModelObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="ccuuwvfyccbytdeuytevafeppqsdcdxy" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>uwfrudtyuyxetcadxwdpxxaduqbtvcuu</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="yfpaxdufbeeptyccafytavssbffpqwuv" Name="OutputObject" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="uytcbptdctpatwceavarrqyfdeaauyst" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>rrxdsdcayswttbdwbbvuasuypvvbeyyb</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="vpeuuxpqsyywtvddaebqqpapdpduvfsu" Name="OutputObject" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="uytcbptdctpatwceavarrqyfdeaauyst" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorMultiplication.pypsub</PyP>
        <Uuid>fbcuxevdqxqetvsbbscpfpsssvbeywqe</Uuid>
        <Name>OperatorMultiplication</Name>
        <Enabled>True</Enabled>
        <ID>qvadccpbfaqttpyfbururqwssvupreya</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="uwfrudtyuyxetcadxwdpxxaduqbtvcuu" Name="Result" />
                <Link NodeId="rrxdsdcayswttbdwbbvuasuypvvbeyyb" Name="Result" />
                <Link NodeId="uytcbptdctpatwceavarrqyfdeaauyst" Name="Length" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="qdypxevxyqcetruuxqdrbbxuvwwswvvy" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>#border rectangle</Name>
        <Enabled>True</Enabled>
        <ID>cryetusswfdbtadyaeeurbrpabrtppcp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo

def function_to_execute(length, width, border_width):    # add the parameter here
    """ implement the script code here """

    return AllplanGeo.Polygon2D.CreateRectangle(AllplanGeo.Point2D(border_width, border_width), AllplanGeo.Point2D(length, width))</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="qvadccpbfaqttpyfbururqwssvupreya" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>sffafwbpcssttpcrbqfebfwefrbuvwfa</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="xvudqesbsxfwtecvbvcsspuxqsuvwuub" Name="Checkbox" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="cryetusswfdbtadyaeeurbrpabrtppcp" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeFormat.pypsub</PyP>
        <Uuid>fwreertcpssftedeadfwdwffedpfteau</Uuid>
        <Name>Format</Name>
        <Enabled>True</Enabled>
        <ID>saefbwbwdfauteavyxvvsfyqesuveudd</ID>
        <DefaultValues>
            <DefaultValue Name="Layer">4307</DefaultValue>
            <DefaultValue Name="UseHelpConstruction">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="tvpxeyueasyptruryddftxupvfccdyea" Name="Result" />
                <Link NodeId="sffafwbpcssttpcrbqfebfwefrbuvwfa" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>udqwuedacbdatpcrxwvqyavrwbbttsvt</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Length">3.175</DefaultValue>
            <DefaultValue Name="Width">3.175</DefaultValue>
            <DefaultValue Name="Height">3.175</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeFormat.pypsub</PyP>
        <Uuid>fwreertcpssftedeadfwdwffedpfteau</Uuid>
        <Name>Format</Name>
        <Enabled>True</Enabled>
        <ID>qvsybftcctawttweyfssastddvtwxcbr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="UseHelpConstruction">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="udqwuedacbdatpcrxwvqyavrwbbttsvt" Name="Box" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>
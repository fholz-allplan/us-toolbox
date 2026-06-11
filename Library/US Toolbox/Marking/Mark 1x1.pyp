<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="4" Text="Main page">
            <Expander TextId="6" Text="Select objects">
                <Node ID="qxtxyywpwurptsxvbawvfxqfexaactbr" />
            </Expander>
            <Expander TextId="7" Text="Marking">
                <Node ID="ftuyftvttesatacwayqfqaasutwduway" />
                <Node ID="xtqtuewsseddtypratqtsxsrarsfufyx" />
                <Node ID="baybxasesuqstvsubptauubrccbsqydx" />
            </Expander>
            <Expander TextId="8" Text="Attribute">
                <Node ID="fsfycqxucvuttxqsxaxbveyecasvwept" />
                <Node ID="dtqdyqxadvypteaabwfypesuuvxfryqr" />
            </Expander>
            <Expander TextId="9" Text="Confirm settings before continuing">
                <Node ID="axxerbpwedectwvxbprfbsaerteswbtw" />
            </Expander>
            <Expander TextId="15" Text="New group" />
        </Tab>
        <Tab TextId="11" Text="Settings">
            <Expander TextId="10" Text="Prefix options">
                <Node ID="cqexexupdasytdxwxqrqtbstqtxrqqpw" />
            </Expander>
            <Expander TextId="16" Text="Suffix options">
                <Node ID="cercqqpccyustyttbepcdfxqdvaurcad" />
            </Expander>
            <Expander TextId="19" Text="Attribute options">
                <Node ID="bxfrvyveyuwwtcqcyxwrvuqqdyccevta" />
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
        <SubElements>Mark 1x1.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Usr\Local\VisualScripts\NodeSelectGeometryObjectUUID.pypsub</PyP>
        <Uuid>cepdfwrtvvcpswbdbvttpaqueaysuees</Uuid>
        <Name>SelectGeometryObjectUUID</Name>
        <Enabled>True</Enabled>
        <ID>qxtxyywpwurptsxvbawvfxqfexaactbr</ID>
        <DefaultValues>
            <DefaultValue Name="DisplayText" Text="Select first object to mark" />
            <DefaultValue Name="AssociativeObject">False</DefaultValue>
            <DefaultValue Name="ObjectType" Visible="false" />
            <DefaultValue Name="ShowObject" Visible="false" />
            <DefaultValue Name="Object" Visible="false" />
            <DefaultValue Name="Object.StartPoint" Visible="false" />
            <DefaultValue Name="Object.EndPoint" Visible="false" />
            <DefaultValue Name="AssociativeObjectUUID" Visible="false" />
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListStringInput.pypsub</PyP>
        <Uuid>wxsuvssarfsqtcwsxxedqwuscwsxcqav</Uuid>
        <Name>ListStringInput</Name>
        <Enabled>True</Enabled>
        <ID>cqexexupdasytdxwxqrqtbstqtxrqqpw</ID>
        <DefaultValues>
            <DefaultValue Name="ListLength">9</DefaultValue>
            <DefaultValue Name="Strings">[ ;W-;FT-;C-;BT-;AS;LOC;R;B]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\ComboBox\NodeStringComboBox.pypsub</PyP>
        <Uuid>00157391-e8a9-42d0-b0eb-7977b90ff4b4</Uuid>
        <Name>StringComboBox</Name>
        <Enabled>True</Enabled>
        <ID>ftuyftvttesatacwayqfqaasutwduway</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="Prefix"> </DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StringList">
                <Link NodeId="cqexexupdasytdxwxqrqtbstqtxrqqpw" Name="Strings" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeStringInput.pypsub</PyP>
        <Uuid>a41ffbd7-e145-4b50-83d1-a10401cff123</Uuid>
        <Name>String Input</Name>
        <Enabled>True</Enabled>
        <ID>xtqtuewsseddtypratqtsxsrarsfufyx</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="First mark">1</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListStringInput.pypsub</PyP>
        <Uuid>wxsuvssarfsqtcwsxxedqwuscwsxcqav</Uuid>
        <Name>ListStringInput</Name>
        <Enabled>True</Enabled>
        <ID>cercqqpccyustyttbepcdfxqdvaurcad</ID>
        <DefaultValues>
            <DefaultValue Name="Strings">[ ;A;B;C]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\ComboBox\NodeStringComboBox.pypsub</PyP>
        <Uuid>00157391-e8a9-42d0-b0eb-7977b90ff4b4</Uuid>
        <Name>StringComboBox</Name>
        <Enabled>True</Enabled>
        <ID>baybxasesuqstvsubptauubrccbsqydx</ID>
        <DefaultValues>
            <DefaultValue Name="String" Text="Suffix"> </DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="StringList">
                <Link NodeId="cercqqpccyustyttbepcdfxqdvaurcad" Name="Strings" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Edit\NodeListIntegerInput.pypsub</PyP>
        <Uuid>dxytycqtdddwtwepyyfxybecbawtruyd</Uuid>
        <Name>ListIntegerInput</Name>
        <Enabled>True</Enabled>
        <ID>bxfrvyveyuwwtcqcyxwrvuqqdyccevta</ID>
        <DefaultValues>
            <DefaultValue Name="ListLength">3</DefaultValue>
            <DefaultValue Name="Numbers">[507;18124;18247]</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\ComboBox\NodeIntegerComboBox.pypsub</PyP>
        <Uuid>23c1ad34-0eb7-4b13-8e27-c7e1cea2caeb</Uuid>
        <Name>IntegerComboBox</Name>
        <Enabled>True</Enabled>
        <ID>fsfycqxucvuttxqsxaxbveyecasvwept</ID>
        <DefaultValues>
            <DefaultValue Name="Value" Text="Attribute number (write)" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="ValueList">
                <Link NodeId="bxfrvyveyuwwtcqcyxwrvuqqdyccevta" Name="Numbers" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>ebyabpadcrrctvvtxwfcdyeycffxstsd</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_BaseElements as AllplanBaseElements
from DocumentManager import DocumentManager

def function_to_execute(attribute_id):
    document_manager = DocumentManager.get_instance()
    doc = document_manager.document
    attribute_name = AllplanBaseElements.AttributeService.GetAttributeName(doc, attribute_id)

    return attribute_name</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="fsfycqxucvuttxqsxaxbveyecasvwept" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>wxtvxuxqspadtfewaddsxcbqbcauutdw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source" ListState="1">
                <Link NodeId="ebyabpadcrrctvvtxwfcdyeycffxstsd" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>dtqdyqxadvypteaabwfypesuuvxfryqr</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Attribute name" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wxtvxuxqspadtfewaddsxcbqbcauutdw" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>yqcuqpfdrxcetfrubpraruvebxxeutxb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">from DocumentManager import DocumentManager
import NemAll_Python_IFW_ElementAdapter as ElementAdapter

def function_to_execute(obj_uuid_str):
    document_manager = DocumentManager.get_instance()
    doc = document_manager.document

    obj_uuid = ElementAdapter.GUID.FromString(obj_uuid_str)
    ele = ElementAdapter.BaseElementAdapter.FromGUID(obj_uuid, doc)

    return ele
</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="qxtxyywpwurptsxvbawvfxqfexaactbr" Name="AssociativeObjectUUID" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>xxsrcuqucufstbsbabxdxbrxebvdcvev</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">def function_to_execute(mark):
    
    if mark.isdecimal():
        return int(mark)
    else:
        return ord(mark[0])</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="xtqtuewsseddtypratqtsxsrarsfufyx" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionX.pypsub</PyP>
        <Uuid>ubypccdvbxvxtywxyrvpdxvrrwqxyerc</Uuid>
        <Name>FunctionX</Name>
        <Enabled>True</Enabled>
        <ID>vfarvydwscwvtwrybcwqywytpvasyuya</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Function">x.isalpha()</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="xxsrcuqucufstbsbabxdxbrxebvdcvev" Name="Parameter" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListLength.pypsub</PyP>
        <Uuid>syadurdfbtxrtvtbyfctqesvcsxfbawx</Uuid>
        <Name>ListLength</Name>
        <Enabled>True</Enabled>
        <ID>ppqfypxxfupdtytdbstxqvqpfcbeqese</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="qxtxyywpwurptsxvbawvfxqfexaactbr" Name="AssociativeObjectUUID" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Fill\NodeListFillIntegerDelta.pypsub</PyP>
        <Uuid>twffppdxpwtateycyvypccuqqrpwvtya</Uuid>
        <Name>ListFillIntegerDelta</Name>
        <Enabled>True</Enabled>
        <ID>yeayuudsbucdtsytaqaabxufqbybtedb</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="StartValue">
                <Link NodeId="xxsrcuqucufstbsbabxdxbrxebvdcvev" Name="Result" />
            </Constraint>
            <Constraint Name="ValueCount">
                <Link NodeId="ppqfypxxfupdtytdbstxqvqpfcbeqese" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueSelector.pypsub</PyP>
        <Uuid>3D2EB7F1-98E3-4FE8-94A5-F11BF479344D</Uuid>
        <Name>OutputTrueSelector</Name>
        <Enabled>True</Enabled>
        <ID>fsdfbecfwxpetaecaxdratqccybvsbfc</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vfarvydwscwvtwrybcwqywytpvasyuya" Name="Result" />
            </Constraint>
            <Constraint Name="Object">
                <Link NodeId="yeayuudsbucdtsytaqaabxufqbybtedb" Name="ValueList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionX.pypsub</PyP>
        <Uuid>ubypccdvbxvxtywxyrvpdxvrrwqxyerc</Uuid>
        <Name>FunctionX</Name>
        <Enabled>True</Enabled>
        <ID>ywpxyaxvrdyptupabawwyyewwpcspvwe</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Function">chr(x)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="fsdfbecfwxpetaecaxdratqccybvsbfc" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>pqqppqscpwddtpwwbetxvuqwxecpycaw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1247</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="yeayuudsbucdtsytaqaabxufqbybtedb" Name="ValueList" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>vxrbwdwfepebtrebxeteqsevvdfddtwu</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="vfarvydwscwvtwrybcwqywytpvasyuya" Name="Result" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="ywpxyaxvrdyptupabawwyyewwpcspvwe" Name="Result" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="pqqppqscpwddtpwwbetxvuqwxecpycaw" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>raydabdpyfeytwtuadecxapusttpersu</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="ftuyftvttesatacwayqfqaasutwduway" Name="String" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="vxrbwdwfepebtrebxeteqsevvdfddtwu" Name="OutputObject" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorAddition.pypsub</PyP>
        <Uuid>tqbypwdbcbsutvayarxurxvyduyaxfcw</Uuid>
        <Name>OperatorAddition</Name>
        <Enabled>True</Enabled>
        <ID>dsbcatspfuxvtfvtytxttwusaystxeyx</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value1">
                <Link NodeId="raydabdpyfeytwtuadecxapusttpersu" Name="Result" />
            </Constraint>
            <Constraint Name="Value2">
                <Link NodeId="baybxasesuqstvsubptauubrccbsqydx" Name="String" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionX.pypsub</PyP>
        <Uuid>ubypccdvbxvxtywxyrvpdxvrrwqxyerc</Uuid>
        <Name>FunctionX</Name>
        <Enabled>True</Enabled>
        <ID>ududfswdqvwutpuayfadwuesrstdwbte</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Function">x.replace(" ", "")</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="dsbcatspfuxvtfvtytxttwusaystxeyx" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\ObjectAccess\NodeGetObjectGeometry.pypsub</PyP>
        <Uuid>sybpxdpqsaeetexqyvseepvrafspaqsy</Uuid>
        <Name>GetObjectGeometry</Name>
        <Enabled>True</Enabled>
        <ID>uxvxesqtwuvctrdubvwutwrtyppwruef</ID>
        <Constraints>
            <Constraint Name="Object">
                <Link NodeId="yqcuqpfdrxcetfrubpraruvebxxeutxb" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>dasepfyptbrqttxwaqcxqfcuasxpqudc</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo

def function_to_execute(element):
    if isinstance(element, AllplanGeo.Polyline2D):
        points3d = [AllplanGeo.Point3D(p.X, p.Y, 0) for p in element.Points]
        return AllplanGeo.Polyline3D(points3d)
    return element
</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="uxvxesqtwuvctrdubvwutwrtyppwruef" Name="Geometry" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodeBoundingBoxCenterPoints.pypsub</PyP>
        <Uuid>dbxcvsdqesudtcexxppqxbxbeysepaxw</Uuid>
        <Name>BoundingBoxCenterPoints</Name>
        <Enabled>True</Enabled>
        <ID>exbrfsauwvcctdxrxwwpbtdavcvwatwu</ID>
        <Constraints>
            <Constraint Name="BoundingBoxObject">
                <Link NodeId="dasepfyptbrqttxwaqcxqfcuasxpqudc" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Palettes\Layout\NodeTextProperty.pypsub</PyP>
        <Uuid>68809AAE-4CAA-4380-9E0D-0B40DB872C5C</Uuid>
        <Name>TextProperty</Name>
        <Enabled>True</Enabled>
        <ID>qwyadxtxcyuetwupaayuwdxsqqrxrcvf</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Alignment">1014</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Layout\NodeText2D.pypsub</PyP>
        <Uuid>5B0F130B-3BF7-4B92-AD87-763BA7CE7FA7</Uuid>
        <Name>Text2D</Name>
        <Enabled>True</Enabled>
        <ID>cebwtsbfrqwfttrrxwwppscebdsyssbb</ID>
        <DefaultValues>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Text">
                <Link NodeId="ududfswdqvwutpuayfadwuesrstdwbte" Name="Result" />
            </Constraint>
            <Constraint Name="RefPoint">
                <Link NodeId="exbrfsauwvcctdxrxwwpbtdavcvwatwu" Name="CenterPoint" />
            </Constraint>
            <Constraint Name="TextProperty">
                <Link NodeId="qwyadxtxcyuetwupaayuwdxsqqrxrcvf" Name="TextProperty" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodePause.pypsub</PyP>
        <Uuid>7A721A7E-9DA5-451D-B180-98DA293A9006</Uuid>
        <Name>Pause</Name>
        <Enabled>True</Enabled>
        <ID>axxerbpwedectwvxbprfbsaerteswbtw</ID>
        <DefaultValues>
            <DefaultValue Name="Continue" Text="Execute" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="yqcuqpfdrxcetfrubpraruvebxxeutxb" Name="Result" />
                <Link NodeId="cebwtsbfrqwfttrrxwwppscebdsyssbb" Name="Text" />
                <Link NodeId="fsfycqxucvuttxqsxaxbveyecasvwept" Name="Value" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>fyfbyuuadtxwtqabacxcwcquqvffqsfp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_BaseElements as AllplanBaseElements
import NemAll_Python_IFW_ElementAdapter as AllplanElementAdapter

def function_to_execute(element, mark, attribute):
    
    element_list = AllplanElementAdapter.BaseElementAdapterList()
    element_list.append(element)
    AllplanBaseElements.ElementsAttributeService.ChangeAttribute(attribute, mark, element_list)

    return 1</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter" ListState="2">
                <Link NodeId="axxerbpwedectwvxbprfbsaerteswbtw" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\NodeRestartScript.pypsub</PyP>
        <Uuid>vctycsppvctxtwyuabxwufwvydqxytws</Uuid>
        <Name>RestartScript</Name>
        <Enabled>True</Enabled>
        <ID>ypyextbwpqqqteevbbppuyfrdewauvxp</ID>
        <Constraints>
            <Constraint Name="NodeConnector">
                <Link NodeId="fyfbyuuadtxwtqabacxcwcquqvffqsfp" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>
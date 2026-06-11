<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="1" Text="Tab name">
            <Expander TextId="7" Text="Geometry">
                <Node ID="ttpefdcvttqatwdpatvevubsyswpqccf" />
                <Node ID="wubssvytbvprtrdtbcurpxttexuyfawt" />
                <Node ID="rqeubqarffretcdexteypabtyvfwyprx" />
                <Node ID="excyewsxrwcbtpedaavbbcpubcqetxyr" />
            </Expander>
            <Expander TextId="8" Text="Format">
                <Node ID="wpxeepefwbyqtxfaydqwprcvyrxecqfp" />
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
        <SubElements>Recess cup.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\NodeCheckboxInput.pypsub</PyP>
        <Uuid>wqpsqybfdwwdtrvrxfswyqfuuvwqrqvw</Uuid>
        <Name>&gt;round</Name>
        <Enabled>True</Enabled>
        <ID>ttpefdcvttqatwdpatvevubsyswpqccf</ID>
        <DefaultValues>
            <DefaultValue Name="Checkbox" Text="Round">True</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;length</Name>
        <Enabled>True</Enabled>
        <ID>wubssvytbvprtrdtbcurpxttexuyfawt</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Width">165.1</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeConvertDataType.pypsub</PyP>
        <Uuid>B543081A-75F8-4497-8571-075BD0792208</Uuid>
        <Name>ConvertDataType</Name>
        <Enabled>True</Enabled>
        <ID>bvyyrwusfaqdttcpauecvwcafvvrayxu</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="TargetType">1246</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Source">
                <Link NodeId="ttpefdcvttqatwdpatvevubsyswpqccf" Name="Checkbox" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Util\NodeFunctionX.pypsub</PyP>
        <Uuid>ubypccdvbxvxtywxyrvpdxvrrwqxyerc</Uuid>
        <Name>FunctionX</Name>
        <Enabled>True</Enabled>
        <ID>ppbtcepbfvxptqqpxextcfursauqadyw</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Function" Text="1 - x">1 - x</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="bvyyrwusfaqdttcpauecvwcafvvrayxu" Name="Output" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;width</Name>
        <Enabled>True</Enabled>
        <ID>rqeubqarffretcdexteypabtyvfwyprx</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Length">101.6</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="IsVisible">
                <Link NodeId="ppbtcepbfvxptqqpxextcfursauqadyw" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;depth</Name>
        <Enabled>True</Enabled>
        <ID>excyewsxrwcbtpedaavbbcpubcqetxyr</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Depth">76.2</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Workflow\Select\NodeOutputTrueFalseSelector.pypsub</PyP>
        <Uuid>75863c9f-7f82-4cbf-a36e-8be184cad143</Uuid>
        <Name>OutputTrueFalseSelector</Name>
        <Enabled>True</Enabled>
        <ID>wqsevtvxcsvxtwuvbruqfebqdruqtbeu</ID>
        <Constraints>
            <Constraint Name="ConditionValue">
                <Link NodeId="ttpefdcvttqatwdpatvevubsyswpqccf" Name="Checkbox" />
            </Constraint>
            <Constraint Name="TrueConditionObject">
                <Link NodeId="wubssvytbvprtrdtbcurpxttexuyfawt" Name="Length" />
            </Constraint>
            <Constraint Name="FalseConditionObject">
                <Link NodeId="rqeubqarffretcdexteypabtyvfwyprx" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDivision.pypsub</PyP>
        <Uuid>xxqqxqquuvxbtrxpaapctdwrfbaqyrfq</Uuid>
        <Name>OperatorDivision</Name>
        <Enabled>True</Enabled>
        <ID>qaqvpwqubvsvtdxdbrxaswdeedfsxtap</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wqsevtvxcsvxtwuvbruqfebqdruqtbeu" Name="OutputObject" />
            </Constraint>
            <Constraint Name="DivisionValue">
                <Link NodeId="wubssvytbvprtrdtbcurpxttexuyfawt" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>vappucpwcbbptyvbytsdecabqybddyeb</ID>
        <Visible>False</Visible>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>eyfbdateasrbtbysysuqtrvwbudvtwtd</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wubssvytbvprtrdtbcurpxttexuyfawt" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>drdwscesfruvtyeyacfuadrccuwdyfwb</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="eyfbdateasrbtbysysuqtrvwbudvtwtd" Name="Result" />
            </Constraint>
            <Constraint Name="Y">
                <Link NodeId="excyewsxrwcbtpedaavbbcpubcqetxyr" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Points\NodePoint3D.pypsub</PyP>
        <Uuid>qqyftetqfwastaxcybxfyfxyqsbxpvpw</Uuid>
        <Name>Point3D</Name>
        <Enabled>True</Enabled>
        <ID>qxsurrtcabuvtsfsbuqcfycaasraubup</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="X">
                <Link NodeId="wubssvytbvprtrdtbcurpxttexuyfawt" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>#sphere radius</Name>
        <Enabled>True</Enabled>
        <ID>wpvbeueeeerbtytsbaxvqvsqpvwewxcv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo
import math
   
def function_to_execute(p1, p2, p3):
    # Extract coordinates
    x1, y1 = p1.X, p1.Y
    x2, y2 = p2.X, p2.Y
    x3, y3 = p3.X, p3.Y

    # Compute determinant
    det = 2 * (x1*(y2 - y3) + x2*(y3 - y1) + x3*(y1 - y2))
    if abs(det) &lt; 1e-6:
        raise ValueError("Points are collinear — cannot define an arc")

    # Compute circle center
    ux = ((x1**2 + y1**2)*(y2 - y3) + (x2**2 + y2**2)*(y3 - y1) +
          (x3**2 + y3**2)*(y1 - y2)) / det
    uy = ((x1**2 + y1**2)*(x3 - x2) + (x2**2 + y2**2)*(x1 - x3) +
          (x3**2 + y3**2)*(x2 - x1)) / det
    center = AllplanGeo.Point2D(ux, uy)

    # Compute radius
    radius = math.sqrt((ux - x1)**2 + (uy - y1)**2)

    # Compute start, intermediate, and end angles
    start_angle = math.atan2(y1 - uy, x1 - ux)
    # start_angle = -100
    mid_angle = math.atan2(y2 - uy, x2 - ux)
    end_angle = math.atan2(y3 - uy, x3 - ux)

    # Determine direction (clockwise or counterclockwise)
    cross = (x2 - x1)*(y3 - y1) - (y2 - y1)*(x3 - x1)
    ccw = cross &gt; 0

    # Build the arc
    arc = AllplanGeo.Arc2D(center, radius, radius, 0.0, start_angle, end_angle, ccw)
    print(arc)
    # arc.SetStartAngle(AllplanGeo.Angle(-3.141592653589/2))
    # print(arc)
    
    return radius</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="vappucpwcbbptyvbytsdecabqybddyeb" Name="Point" />
                <Link NodeId="drdwscesfruvtyeyacfuadrccuwdyfwb" Name="Point" />
                <Link NodeId="qxsurrtcabuvtsfsbuqcfycaasraubup" Name="Point" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>qvbqybudwawwtxpuabuufbvbfrevtefu</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wpvbeueeeerbtytsbaxvqvsqpvwewxcv" Name="Result" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="excyewsxrwcbtpedaavbbcpubcqetxyr" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeSphere.pypsub</PyP>
        <Uuid>wxaxaqebvqxwtqttybwqecarxarptftd</Uuid>
        <Name>Sphere</Name>
        <Enabled>True</Enabled>
        <ID>bactrwsscauxtqwbyravbpyvsxswsted</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CenterPoint">Point3D(0.0, 0.0, 6.6145833333)</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="wpvbeueeeerbtytsbaxvqvsqpvwewxcv" Name="Result" />
            </Constraint>
            <Constraint Name="CenterPoint.Z">
                <Link NodeId="qvbqybudwawwtxpuabuufbvbfrevtefu" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>fcyxqafdxtpttvqwaaxqdtysprsufvfy</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo
def function_to_execute(geo):    
    err, object = AllplanGeo.CreatePolyhedron(geo, AllplanGeo.ApproximationSettings())
    return object</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="bactrwsscauxtqwbyravbpyvsxswsted" Name="Sphere" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDouble.pypsub</PyP>
        <Uuid>qerarwdwwvybtwwpybfsexvqvdyqutdt</Uuid>
        <Name>OperatorDouble</Name>
        <Enabled>True</Enabled>
        <ID>rbaqcvwxdtwptaueyqtctxbwwucvpata</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="wpvbeueeeerbtytsbaxvqvsqpvwewxcv" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>tbwprpudffwutdqubybwcefruufdbdcr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementPointXPosition">1013</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition">1013</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="rbaqcvwxdtwptaueyqtctxbwwucvpata" Name="Result" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="rbaqcvwxdtwptaueyqtctxbwwucvpata" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="rbaqcvwxdtwptaueyqtctxbwwucvpata" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeSubtraction.pypsub</PyP>
        <Uuid>efxxqvyasqwftcbeyxwvqrytaveqfbar</Uuid>
        <Name>Subtraction</Name>
        <Enabled>True</Enabled>
        <ID>xrcbbrpxsvyvtccqyfwycrccydcpvrpe</ID>
        <Constraints>
            <Constraint Name="ObjectToSubtractFrom">
                <Link NodeId="fcyxqafdxtpttvqwaaxqdtysprsufvfy" Name="Result" />
            </Constraint>
            <Constraint Name="ObjectToSubtract">
                <Link NodeId="tbwprpudffwutdqubybwcefruufdbdcr" Name="Box" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeScale.pypsub</PyP>
        <Uuid>awcxprxeurudtpdfyruxaevxdxpwqxpy</Uuid>
        <Name>Scale</Name>
        <Enabled>True</Enabled>
        <ID>crxwurevfvxbtrpcyassvxaectttvexe</ID>
        <Visible>False</Visible>
        <Constraints>
            <Constraint Name="XFactor">
                <Link NodeId="qaqvpwqubvsvtdxdbrxaswdeedfsxtap" Name="Result" />
            </Constraint>
            <Constraint Name="ObjectsToScale">
                <Link NodeId="xrcbbrpxsvyvtccqyfwycrccydcpvrpe" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeFormat.pypsub</PyP>
        <Uuid>fwreertcpssftedeadfwdwffedpfteau</Uuid>
        <Name>Format</Name>
        <Enabled>True</Enabled>
        <ID>wpxeepefwbyqtxfaydqwprcvyrxecqfp</ID>
        <DefaultValues>
            <DefaultValue Name="Pen" Visible="false" />
            <DefaultValue Name="PenByLayer" Visible="false" />
            <DefaultValue Name="Stroke" Visible="false" />
            <DefaultValue Name="StrokeByLayer" Visible="false" />
            <DefaultValue Name="ColorByLayer" Visible="false" />
            <DefaultValue Name="UseHelpConstruction" Visible="false" />
            <DefaultValue Name="Surface" Visible="false" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Objects">
                <Link NodeId="crxwurevfvxbtrpcyassvxaectttvexe" Name="Objects" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>
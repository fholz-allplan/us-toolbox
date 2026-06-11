<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="11" Text="Tab name">
            <Expander TextId="10" Text="Parameters">
                <Node ID="bfebyvbbsqtttbtsxyxwvwqvubxsbvwc" />
                <Node ID="trccqsyqdwxvtxycyapawprtyacsdryv" />
                <Node ID="prewcqcbcxqttvrparcyufrsuxutxyef" />
                <Node ID="tddxftdvvtpxtqfwbtfffuybxeawyxex" />
                <Node ID="dbrrfvvtetwdtypabrutbpwqaqvxvauy" />
                <Node ID="aqpatsuxrryxtqufyyfeeutevpceverf" />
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
        <SubElements>Lifting pin eye anchor.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\InputControls\Layout\NodePicture.pypsub</PyP>
        <Uuid>4f7fec96-4113-470f-9c10-a64c60e7b779</Uuid>
        <Name>Picture</Name>
        <Enabled>True</Enabled>
        <ID>bfebyvbbsqtttbtsxyxwvwqvubxsbvwc</ID>
        <DefaultValues>
            <DefaultValue Name="Picture">Lifting pin eye anchor 1.png</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;length</Name>
        <Enabled>True</Enabled>
        <ID>trccqsyqdwxvtxycyapawprtyacsdryv</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Length        L">120.65</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;head diameter</Name>
        <Enabled>True</Enabled>
        <ID>prewcqcbcxqttvrparcyufrsuxutxyef</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Head diameter    HD">36.5125</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;rod diameter</Name>
        <Enabled>True</Enabled>
        <ID>tddxftdvvtpxtqfwbtfffuybxeawyxex</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Rod diameter    RD">19.05</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;hole diameter</Name>
        <Enabled>True</Enabled>
        <ID>dbrrfvvtetwdtypabrutbpwqaqvxvauy</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Hole diameter       D">22.225</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Modernized Library\Allplan Common\Palette Controls\NodeLengthInput.pypsub</PyP>
        <Uuid>9369cfcc-e084-4a1b-a5b1-b30c1be89367</Uuid>
        <Name>&gt;&gt;width</Name>
        <Enabled>True</Enabled>
        <ID>aqpatsuxrryxtqufyyfeeutevpceverf</ID>
        <DefaultValues>
            <DefaultValue Name="Length" Text="Width       W">42.8625</DefaultValue>
        </DefaultValues>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>dycpyfqxctuetfwsarexyrdwfbxpyvaq</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="aqpatsuxrryxtqufyyfeeutevpceverf" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorSubtraction.pypsub</PyP>
        <Uuid>xpwvxvxsuefrtwfsxwddbdutvfytxdcf</Uuid>
        <Name>OperatorSubtraction</Name>
        <Enabled>True</Enabled>
        <ID>fwwtrbctpvsytwvabdatxrbacrcqvqcv</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="trccqsyqdwxvtxycyapawprtyacsdryv" Name="Length" />
            </Constraint>
            <Constraint Name="SubtractionValue">
                <Link NodeId="dycpyfqxctuetfwsarexyrdwfbxpyvaq" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>taqxrstrpdbftapxxdcbrrcaptpfxspt</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CenterPoint">Point3D(0.0, 0.0, 99.21875)</DefaultValue>
            <DefaultValue Name="DirectionVector">Vector3D(0.0, 304.8, 0.0)</DefaultValue>
            <DefaultValue Name="CenterPointZPosition">1072</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="dycpyfqxctuetfwsarexyrdwfbxpyvaq" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="tddxftdvvtpxtqfwbtfffuybxeawyxex" Name="Length" />
            </Constraint>
            <Constraint Name="CenterPoint.Z">
                <Link NodeId="fwwtrbctpvsytwvabdatxrbacrcqvqcv" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>rwxyrsbvdbfatuyeaprucftxacbdbbtp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo

def function_to_execute(geo):
    
    err, object = AllplanGeo.CreatePolyhedron(geo, AllplanGeo.ApproximationSettings())

    return object</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="taqxrstrpdbftapxxdcbrrcaptpfxspt" Name="Cylinder" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>pxfveyuterxvttdbbvaaddcttwpfdptb</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="prewcqcbcxqttvrparcyufrsuxutxyef" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>ypxdyccwryvbtscdaqcydabewsbvaexu</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="tddxftdvvtpxtqfwbtfffuybxeawyxex" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>tyuyqbaauvwytqyrxytbarytbqpuppry</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="pxfveyuterxvttdbbvaaddcttwpfdptb" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="ypxdyccwryvbtscdaqcydabewsbvaexu" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>swpayqaxvecptvcuxfeecudyruybeaqr</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo

def function_to_execute(geo):
    
    err, object = AllplanGeo.CreatePolyhedron(geo, AllplanGeo.ApproximationSettings())

    return object</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="tyuyqbaauvwytqyrxytbarytbqpuppry" Name="Cylinder" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>rspfepcybevttpbcxxfratdfwrvaywyt</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="ypxdyccwryvbtscdaqcydabewsbvaexu" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="fwwtrbctpvsytwvabdatxrbacrcqvqcv" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>xtwrrcvydaqdtaedbfbyuftewyprfuwa</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo

def function_to_execute(geo):
    
    err, object = AllplanGeo.CreatePolyhedron(geo, AllplanGeo.ApproximationSettings())

    return object</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="rspfepcybevttpbcxxfratdfwrvaywyt" Name="Cylinder" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeBox.pypsub</PyP>
        <Uuid>tsuwpydcwabvtuexyffsfxetaxrxaqab</Uuid>
        <Name>Box</Name>
        <Enabled>True</Enabled>
        <ID>uwrpectefdcstxtaaesuaeabacpeaxwb</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="PlacementPointXPosition">1013</DefaultValue>
            <DefaultValue Name="PlacementPointYPosition">1013</DefaultValue>
            <DefaultValue Name="PlacementPointZPosition">1014</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Length">
                <Link NodeId="aqpatsuxrryxtqufyyfeeutevpceverf" Name="Length" />
            </Constraint>
            <Constraint Name="Width">
                <Link NodeId="tddxftdvvtpxtqfwbtfffuybxeawyxex" Name="Length" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="dycpyfqxctuetfwsarexyrdwfbxpyvaq" Name="Result" />
            </Constraint>
            <Constraint Name="PlacementPoint.Z">
                <Link NodeId="fwwtrbctpvsytwvabdatxrbacrcqvqcv" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeUnion.pypsub</PyP>
        <Uuid>syyduuaweftbtwpwacxawyeyeyucpbpr</Uuid>
        <Name>Union</Name>
        <Enabled>True</Enabled>
        <ID>vqvqbrbsqdsttwwyyfubbppqravaybtv</ID>
        <Constraints>
            <Constraint Name="ObjectsToUnify">
                <Link NodeId="rwxyrsbvdbfatuyeaprucftxacbdbbtp" Name="Result" />
                <Link NodeId="swpayqaxvecptvcuxfeecudyruybeaqr" Name="Result" />
                <Link NodeId="xtwrrcvydaqdtaedbfbyuftewyprfuwa" Name="Result" />
                <Link NodeId="uwrpectefdcstxtaaesuaeabacpeaxwb" Name="Box" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorHalve.pypsub</PyP>
        <Uuid>6fdcbb04-a679-4e14-8a26-80793ff9f1dd</Uuid>
        <Name>OperatorHalve</Name>
        <Enabled>True</Enabled>
        <ID>yexvrbvrsuartrpwxurasdquvyxsuvpr</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="dbrrfvvtetwdtypabrutbpwqaqvxvauy" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Operators\NodeOperatorDouble.pypsub</PyP>
        <Uuid>qerarwdwwvybtwwpybfsexvqvdyqutdt</Uuid>
        <Name>OperatorDouble</Name>
        <Enabled>True</Enabled>
        <ID>pvbdsbxwqbyettxpbtsxpsbqfeuyxqvc</ID>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="tddxftdvvtpxtqfwbtfffuybxeawyxex" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Objects\NodeCylinder.pypsub</PyP>
        <Uuid>rvacdvrwddwctqtpbvtuwaevxasbusyq</Uuid>
        <Name>Cylinder</Name>
        <Enabled>True</Enabled>
        <ID>abcywyetqswrtvabybbdxsfyyescrbfp</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="CenterPoint">Point3D(0.0, 0.0, 99.21875)</DefaultValue>
            <DefaultValue Name="DirectionVector">Vector3D(0.0, 304.8, 0.0)</DefaultValue>
            <DefaultValue Name="CenterPointZPosition">1072</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Radius">
                <Link NodeId="yexvrbvrsuartrpwxurasdquvyxsuvpr" Name="Result" />
            </Constraint>
            <Constraint Name="Height">
                <Link NodeId="pvbdsbxwqbyettxpbtsxpsbqfeuyxqvc" Name="Result" />
            </Constraint>
            <Constraint Name="CenterPoint.Z">
                <Link NodeId="fwwtrbctpvsytwvabdatxrbacrcqvqcv" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>vappwvasvrpvtxyabqrpqwyrscayyerv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo

def function_to_execute(geo):
    
    err, object = AllplanGeo.CreatePolyhedron(geo, AllplanGeo.ApproximationSettings())

    return object</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="abcywyetqswrtvabybbdxsfyyescrbfp" Name="Cylinder" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>ervpuuxvqxqwtyupbvtwtteywxvauxxv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="FromPoint">Point3D(0.0, 0.0, 22.225)</DefaultValue>
            <DefaultValue Name="ToPoint">Point3D(22.225, 0.0, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="vappwvasvrpvtxyabqrpqwyrscayyerv" Name="Result" />
            </Constraint>
            <Constraint Name="FromPoint.Z">
                <Link NodeId="dbrrfvvtetwdtypabrutbpwqaqvxvauy" Name="Length" />
            </Constraint>
            <Constraint Name="ToPoint.X">
                <Link NodeId="dbrrfvvtetwdtypabrutbpwqaqvxvauy" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeMoveByPoints.pypsub</PyP>
        <Uuid>pfcucfeppxbdtxvyyysydtwawdsqdqes</Uuid>
        <Name>MoveByPoints</Name>
        <Enabled>True</Enabled>
        <ID>sdyfqevwxcqctxcqxsabyrsruebewrtv</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="FromPoint">Point3D(22.225, 0.0, 22.225)</DefaultValue>
            <DefaultValue Name="ToPoint">Point3D(0.0, 0.0, 0.0)</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToMove">
                <Link NodeId="vappwvasvrpvtxyabqrpqwyrscayyerv" Name="Result" />
            </Constraint>
            <Constraint Name="FromPoint.X">
                <Link NodeId="dbrrfvvtetwdtypabrutbpwqaqvxvauy" Name="Length" />
            </Constraint>
            <Constraint Name="FromPoint.Z">
                <Link NodeId="dbrrfvvtetwdtypabrutbpwqaqvxvauy" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\BooleanOperations\NodeSubtraction.pypsub</PyP>
        <Uuid>efxxqvyasqwftcbeyxwvqrytaveqfbar</Uuid>
        <Name>Subtraction</Name>
        <Enabled>True</Enabled>
        <ID>xevysutrfvxxtryqbdtcvfyfxbxebtqf</ID>
        <Constraints>
            <Constraint Name="ObjectToSubtractFrom">
                <Link NodeId="vqvqbrbsqdsttwwyyfubbppqravaybtv" Name="Object" />
            </Constraint>
            <Constraint Name="ObjectToSubtract">
                <Link NodeId="ervpuuxvqxqwtyupbvtwtteywxvauxxv" Name="Objects" />
                <Link NodeId="sdyfqevwxcqctxcqxsabyrsruebewrtv" Name="Objects" />
                <Link NodeId="vappwvasvrpvtxyabqrpqwyrscayyerv" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Transformation\NodeRotate.pypsub</PyP>
        <Uuid>ppxaydvfxuadtwtrbutwxbqfwcftbree</Uuid>
        <Name>Rotate</Name>
        <Enabled>True</Enabled>
        <ID>aaereuddrduvtdrdxqxdtteffwruxqds</ID>
        <Visible>False</Visible>
        <DefaultValues>
            <DefaultValue Name="YAngle">180.0</DefaultValue>
            <DefaultValue Name="CreateModelObjects">True</DefaultValue>
            <DefaultValue Name="CreateHandles">False</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="ObjectsToRotate">
                <Link NodeId="xevysutrfvxxtryqbdtcvfyfxbxebtqf" Name="Object" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>
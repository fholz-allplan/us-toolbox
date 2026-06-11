<?xml version="1.0" encoding="utf-8"?>
<Element>
    <PropertyPalette>
        <Tab TextId="1" Text="Tab name">
            <Expander Text="Selection">
                <Node ID="tscwddfvtpxwtvauxptxyfpaeccqquwf" />
            </Expander>
            <Expander Text="Settings">
                <Node ID="efyeewbcqqcbtyyryceptapfqrssuuwu" />
            </Expander>
            <Expander Text="Results">
                <Node ID="sdqxxwrtevyqtbcpxtrvcptuqxqswwss" />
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
        <SubElements>Find polygon disconnects.pyp</SubElements>
    </Script>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\ModelObjects\Selection\NodeSelectCurvesByAreaInput.pypsub</PyP>
        <Uuid>137983c9-c3c1-4141-8ba1-3a6687ee656e</Uuid>
        <Name>SelectCurvesByAreaInput</Name>
        <Enabled>True</Enabled>
        <ID>tscwddfvtpxwtvauxptxyfpaeccqquwf</ID>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Math\Script\NodeExecPythonScript.pypsub</PyP>
        <Uuid>222C1220-BF36-4B7D-AAF9-A9FFF1C3B73A</Uuid>
        <Name>ExecPythonScript</Name>
        <Enabled>True</Enabled>
        <ID>ytvxcedarwbstqyryqefwssaxsvubdrd</ID>
        <DefaultValues>
            <DefaultValue Name="Script">import NemAll_Python_Geometry as AllplanGeo

def function_to_execute(curves):
    points = []
    
    for curve in curves:
        points.append(curve.GetStartPoint())
        points.append(curve.GetEndPoint())
        
    counts = [[x,points.count(x)] for x in set(points)]

    unmatched = []
    
    for x in set(points):
        if points.count(x) == 1:
            unmatched.append(AllplanGeo.Point3D(x))
            
    return unmatched</DefaultValue>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="Parameter">
                <Link NodeId="tscwddfvtpxwtvauxptxyfpaeccqquwf" Name="SelectedGeometry" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\Geometry\Curves\NodeCircle3D.pypsub</PyP>
        <Uuid>brcabfvpcvfwtsdpaerrbwcevyvsstbt</Uuid>
        <Name>Circle3D</Name>
        <Enabled>True</Enabled>
        <ID>efyeewbcqqcbtyyryceptapfqrssuuwu</ID>
        <DefaultValues>
            <DefaultValue Name="Radius" Text="Highlight radius">609.6</DefaultValue>
            <DefaultValue Name="NormalVector" Visible="false" />
            <DefaultValue Name="NormalVector.X" Visible="false" />
            <DefaultValue Name="NormalVector.Y" Visible="false" />
            <DefaultValue Name="NormalVector.Z" Visible="false" />
            <DefaultValue Name="CreateModelObjects">True</DefaultValue>
            <DefaultValue Name="CreateModelPreviewObjects">True</DefaultValue>
        </DefaultValues>
        <Constraints>
            <Constraint Name="CenterPoint">
                <Link NodeId="ytvxcedarwbstqyryqefwssaxsvubdrd" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\List\Access\NodeListLength.pypsub</PyP>
        <Uuid>syadurdfbtxrtvtbyfctqesvcsxfbawx</Uuid>
        <Name>ListLength</Name>
        <Enabled>True</Enabled>
        <ID>cqvbfefpvvpdtpdsyapcuysebdpxtree</ID>
        <Constraints>
            <Constraint Name="List">
                <Link NodeId="ytvxcedarwbstqyryqefwssaxsvubdrd" Name="Result" />
            </Constraint>
        </Constraints>
    </SubElement>
    <SubElement>
        <PyP>Etc\VisualScripts\NodeLib\Classic Library\General\NodeShowInPalette.pypsub</PyP>
        <Uuid>wsusctbsrtfutwatbqefersswqfrrwqy</Uuid>
        <Name>ShowInPalette</Name>
        <Enabled>True</Enabled>
        <ID>sdqxxwrtevyqtbcpxtrvcptuqxqswwss</ID>
        <DefaultValues>
            <DefaultValue Name="ValueInPalette" Text="Unmached ends found" />
        </DefaultValues>
        <Constraints>
            <Constraint Name="Value">
                <Link NodeId="cqvbfefpvvpdtpdsyapcuysebdpxtree" Name="Length" />
            </Constraint>
        </Constraints>
    </SubElement>
</Element>